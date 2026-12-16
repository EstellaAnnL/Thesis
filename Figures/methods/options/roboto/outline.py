from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from pathlib import Path
import re
fonts={w:instantiateVariableFont(TTFont('/tmp/methodRoboto.ttf'),{'wght':w,'wdth':100}) for w in [400,500,600,700]}
for p in Path('editable').glob('*.svg'):
 def convert(m):
  attrs=dict(re.findall(r'([\w-]+)="([^"]+)"',m[1]))
  f=fonts[int(attrs['font-weight'])];g=f.getGlyphSet();size=int(attrs['font-size']);scale=size/f['head'].unitsPerEm
  assert size*889/1800>=10
  x,y=int(attrs['x']),int(attrs['y']);a=[];width=0
  for c in m[2]:
   glyph=g[f.getBestCmap()[ord(c)]];pen=SVGPathPen(g);glyph.draw(pen)
   if pen.getCommands():a.append(f'<path transform="translate({width})" d="{pen.getCommands()}"/>')
   width+=glyph.width
  if width*scale>(326 if p.stem=='workflows' else 430):print(m[2],round(width*scale))
  return f'<g aria-label="{m[2]}" fill="{attrs["fill"]}" transform="translate({x-width*scale/2} {y}) scale({scale} {-scale})">'+''.join(a)+'</g>'
 Path(p.name).write_text(re.sub(r'<text ([^>]+)>([^<]*)</text>',convert,p.read_text()))
