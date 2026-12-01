import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { readdir, readFile, writeFile, watch } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';

const studies = new URL('../Studies/', import.meta.url);
const output = new URL('../material literature review/Study-Evidence-Feed.md', import.meta.url);
const fields = [
  'Materials', 'Specimen dimensions', 'Formulation and preparation',
  'Conditioning', 'Measurements and findings', 'Evidence locator',
];

function metadata(text, key) {
  const header = text.match(/^---\n([\s\S]*?)\n---(?:\n|$)/)?.[1] ?? '';
  return header.match(new RegExp('^' + key + ':\\s*(.+)$', 'm'))?.[1]
    .trim().replace(/^(['"])(.*)\1$/, '$2');
}

function methodText(markdown) {
  const body = markdown.replace(/^```[^\n]*\n[\s\S]*?^```[ \t]*$/gm, '');
  return body.match(/^## Experimental and material methods\s*\n([\s\S]*?)(?=^## |$\s*(?![\s\S]))/m)?.[1]
    ?.split('\n')
    .filter(line => !/^\s*!\[/.test(line) && !/\[(?:Figure source and credits|Original source and credit|Figure context and credits|View source illustration)/i.test(line))
    .join('\n').trim() ?? '';
}

async function render() {
  const entries = (await readdir(studies, { withFileTypes: true }))
    .filter(entry => entry.isFile() && entry.name.toLowerCase().endsWith('.md'))
    .sort((a, b) => a.name < b.name ? -1 : a.name > b.name ? 1 : 0);

  const blocks = await Promise.all(entries.map(async ({ name }) => {
    const escaped = encodeURIComponent(name).replace(/'/g, '%27').replace(/\(/g, '%28').replace(/\)/g, '%29');
    const body = (await readFile(new URL(escaped, studies), 'utf8')).replace(/^\uFEFF/, '').replace(/\r\n/g, '\n');
    const title = metadata(body, 'title') || body.match(/^# (.+)$/m)?.[1] || name.slice(0, -3);
    const source = metadata(body, 'source');
    const type = metadata(body, 'evidence_type');
    const methods = methodText(body);
    const extracted = fields.map(field => {
      const line = methods.split('\n').find(value => value.startsWith('- ' + field + ': '));
      return line?.trim();
    }).filter(Boolean);
    const origin = ['[Study note](../Studies/' + escaped + ')'];
    if (source && /^https?:\/\/[^\s<>]+$/.test(source)) origin.push('[Primary source](<' + source + '>)');
    return {
      title, link: '../Studies/' + escaped,
      content: ['## ' + title, origin.join(' · '), type,
        extracted.length ? extracted.join('\n') :
          (methods ? '**Existing methods summary**\n\n' + methods : '**Material evidence pending.** Add the methods section to the study note.')].filter(Boolean).join('\n\n'),
    };
  }));

  return [
    '# Study evidence feed',
    'This note is generated from the Studies folder. Edit the study note to change the evidence here. Published-method summaries and author-entered data carry through as written. Comparative conclusions and experiment decisions remain in the material review.',
    '[Material review index](README.md) · ' + entries.length + ' study records',
    '## Study index\n\n' + blocks.map(({ title, link }) => '- [' + title.replace(/\]/g, '\\]') + '](' + link + ')').join('\n'),
    ...blocks.map(({ content }) => content),
  ].join('\n\n') + '\n';
}

async function update(check) {
  const graphScript = fileURLToPath(new URL('./update-material-graph.mjs', import.meta.url));
  await promisify(execFile)(process.execPath, [graphScript, ...(check ? ['--check'] : [])]);
  const next = await render();
  let previous;
  try {
    previous = (await readFile(output, 'utf8')).replace(/\r\n/g, '\n');
  } catch (error) {
    if (error.code !== 'ENOENT') throw error;
  }
  if (previous === next) return;
  if (check) throw new Error('Study evidence feed is stale. Run node scripts/update-material-review.mjs and commit the generated note.');
  await writeFile(output, next, 'utf8');
  console.log('Updated ' + fileURLToPath(output));
}

if (process.argv.includes('--watch')) {
  const changes = watch(studies);
  await update(false);
  console.log('Watching Studies for changes. Press Ctrl+C to stop.');
  for await (const event of changes) {
    if (!event.filename || event.filename.toLowerCase().endsWith('.md')) {
      try {
        await update(false);
      } catch (error) {
        console.error(error.message);
      }
    }
  }
} else {
  await update(process.argv.includes('--check'));
}
