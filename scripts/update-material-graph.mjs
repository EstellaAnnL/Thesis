import { readFile, writeFile, readdir, mkdir } from 'node:fs/promises';
const root = new URL('../', import.meta.url);
const read = path => readFile(new URL(path, root), 'utf8');
const data = JSON.parse(await read('data/material-graph.json'));
const families = [
  { id: 'timber', label: 'Timber', subtitle: 'Species', color: '#b67c40' },
  { id: 'clay', label: 'Clay / Earth', subtitle: 'Recipes', color: '#db527f' },
  { id: 'fiber', label: 'Fiber', subtitle: 'Natural resources', color: '#518b72' },
];
const ids = new Set();
for (const node of data.nodes) {
  if (ids.has(node.id) || !families.some(f => f.id === node.family)) throw Error('Invalid node: ' + node.id);
  ids.add(node.id);
}
const files = await readdir(new URL('Studies/', root));
const studyCache = new Map();
async function study(number) {
  if (studyCache.has(number)) return studyCache.get(number);
  const file = files.find(f => f.startsWith(String(number).padStart(2, '0') + '-'));
  if (!file) throw Error('Missing study ' + number);
  const text = await read('Studies/' + file);
  const result = { title: text.match(/^title: "(.+)"/m)?.[1] || file, path: 'Studies/' + file,
    source: text.match(/^source: "(.+)"/m)?.[1] };
  studyCache.set(number, result);
  return result;
}
for (const record of [...data.recipes, ...data.connections]) {
  for (const id of record.members) if (!ids.has(id)) throw Error('Unknown member ' + id);
  if (data.recipes.includes(record) && !ids.has(record.id)) throw Error('Unknown recipe ' + record.id);
  if (record.study) record.project = await study(record.study);
  if (!record.project?.path) throw Error('Missing evidence for ' + record.id);
}
const safeName = label => label.replace(/[\\/:*?"<>|]/g, '-').replace(/\s+/g, ' ').trim();
const hubPath = family => 'Materials/' + ({ timber: 'Timber', clay: 'Clay and Earth', fiber: 'Fiber' }[family]);
const notePath = node => `Materials/${node.family === 'clay' ? 'Recipes' : node.family === 'timber' ? 'Species' : 'Resources'}/${safeName(node.label)}.md`;
const wiki = node => `[[${notePath(node).slice(0, -3)}|${node.label}]]`;
const outputs = new Map();
const records = [...data.recipes, ...data.connections];
const researchRecords = records.filter(record => record.study || record.project.source);
const researchPath = record => 'Materials/Research/' + safeName(record.project.title);
const evidenceLink = record => researchRecords.includes(record)
  ? `[[${researchPath(record)}|${record.project.title}]]`
  : `[[${record.project.path.slice(0, -3)}|${record.project.title}]]`;
// A visible source node connects the materials recorded in the same study.
// This records provenance, not proof that all alternative constituents share one specimen.
for (const path of new Set(researchRecords.map(researchPath))) {
  const group = researchRecords.filter(record => researchPath(record) === path);
  const project = group[0].project;
  const materialIds = [...new Set(group.flatMap(record => [record.id, ...record.members]))]
    .filter(id => ids.has(id));
  outputs.set(path + '.md', `---\ntype: research-provenance\ntags: [research-source]\n---\n\n# ${project.title}\n\n[[${project.path.slice(0, -3)}|Full study / evidence note]]${project.source ? ` · [Primary source](${project.source})` : ''}\n\n## Documented materials and recipes\n\n${materialIds.map(id => '- ' + wiki(data.nodes.find(node => node.id === id))).join('\n')}\n\n## Relationship and scope\n\n${group.map(record => '- ' + (record.relation || record.detail || record.status)).join('\n')}\n\nConnections identify the source of the material evidence. Alternatives and separate component streams are not necessarily constituents of one tested specimen. See the recipe and full study note before combining them.\n`);
}
for (const node of data.nodes) {
  const records = [...data.recipes, ...data.connections].filter(r => r.id === node.id || r.members.includes(node.id));
  const linked = [...new Set(records.flatMap(r => r.id === node.id ? r.members : (ids.has(r.id) ? [r.id] : [])))].filter(id => id !== node.id).map(id => data.nodes.find(n => n.id === id));
  const family = families.find(f => f.id === node.family);
  outputs.set(notePath(node), `---\ntype: material\nfamily: ${node.family}\n${node.proposed ? 'tags: [proposed]\n' : ''}---\n\n# ${node.label}\n\n[[${hubPath(family.id)}|${family.label}]]\n\n${node.detail}\n\n## Material connections\n\n${linked.map(n => '- ' + wiki(n)).join('\n') || 'No cross-material constituent verified in the reviewed record.'}\n\n## Project evidence\n\n${records.length ? records.map(r => `- ${evidenceLink(r)} — ${r.status || 'Documented assembly'}; ${r.relation || r.detail}${r.source_note ? `. [[material literature review/${r.source_note.slice(0, -3)}|Recipe evidence]]` : ''}`).join('\n') : 'Reserve candidate; see [[material literature review/Material-Review-Conclusion|material selection conclusion]].'}\n`);
}
for (const family of families) outputs.set(`${hubPath(family.id)}.md`, `# ${family.label}\n\n${family.subtitle}\n\n${data.nodes.filter(n => n.family === family.id).map(n => '- ' + wiki(n)).join('\n')}\n`);
let stale = false;
for (const [path, generated] of outputs) {
  let previous; try { previous = await read(path); } catch (e) { if (e.code !== 'ENOENT') throw e; }
  // The graph preview is maintained with the research views, outside the generated material list.
  const previewHeading = '\n## Evidence graph preview\n';
  const previewStart = path === 'Materials/Timber.md' || path === 'Materials/Clay and Earth.md'
    ? previous?.indexOf(previewHeading) ?? -1
    : -1;
  const content = previewStart >= 0
    ? generated.trimEnd() + '\n' + previous.slice(previewStart)
    : generated;
  if (previous === content) continue;
  if (process.argv.includes('--check')) { console.error('Stale: ' + path); stale = true; continue; }
  const url = new URL(path, root);
  await mkdir(new URL('./', url), { recursive: true });
  await writeFile(url, content);
}
if (stale) process.exitCode = 1;
else console.log(`Material graph current: ${families.length} families, ${data.nodes.length} secondary nodes, ${data.recipes.length} recipe records.`);
