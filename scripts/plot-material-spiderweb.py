#!/usr/bin/env python3
"""Spiderweb evidence profiles covering the complete current material register.
All material profiles are pink; width, dash and marker shape distinguish selections.
This plots evidence categories, never normalized physical performance or suitability.
"""
from pathlib import Path
import json,math,html,textwrap,csv
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'Figures/material-spiderweb';OUT.mkdir(parents=True,exist_ok=True)
D=json.loads((ROOT/'data/material-spiderweb.json').read_text());CR={p['id']:p for p in json.loads((ROOT/'data/material-criteria.json').read_text())['plots']}
INK='#242428';GRAY='#767680';GRID='#dedee5'
SELECTED=[dict(color='#d90067',width=4.5,dash=[],shape='circle'),dict(color='#d90067',width=4.5,dash=[15,7],shape='square'),dict(color='#d90067',width=4.5,dash=[3,6],shape='triangle')]
DASHES=[[9,6],[2,5],[12,4,2,4],[],[18,6],[5,4]]
SHAPES=['diamond','cross','square','triangle','circle','plus']
class Canvas:
 def __init__(self,w,h):self.w=w;self.h=h;self.ops=[dict(op='rect',x=0,y=0,w=w,h=h,fill='#ffffff',stroke=None)]
 def text(self,x,y,s,size=17,c=INK,bold=False):self.ops.append(dict(op='text',x=x,y=y,text=s,size=size,fill=c,bold=bold))
 def line(self,x,y,x2,y2,c=GRID,w=1,dash=None):self.ops.append(dict(op='line',x=x,y=y,x2=x2,y2=y2,stroke=c,width=w,dash=dash or []))
 def polygon(self,pts,fill,stroke,width=1):self.ops.append(dict(op='polygon',points=pts,fill=fill,stroke=stroke,width=width))
 def marker(self,x,y,c,r=5,shape='circle',missing=False):
  fill='#ffffff' if missing else c
  if shape=='circle':self.ops.append(dict(op='circle',x=x,y=y,r=r,fill=fill,stroke=c,width=1.6))
  elif shape=='square':self.ops.append(dict(op='rect',x=x-r,y=y-r,w=r*2,h=r*2,fill=fill,stroke=c,width=1.6))
  elif shape=='triangle':self.polygon([[x,y-r*1.25],[x+r*1.1,y+r],[x-r*1.1,y+r]],fill,c,1.6)
  elif shape=='diamond':self.polygon([[x,y-r*1.3],[x+r,y],[x,y+r*1.3],[x-r,y]],fill,c,1.3)
  elif shape=='cross':self.line(x-r,y-r,x+r,y+r,c,1.6);self.line(x-r,y+r,x+r,y-r,c,1.6)
  else:self.line(x-r,y,x+r,y,c,1.6);self.line(x,y-r,x,y+r,c,1.6)
 def save(self,name):
  path=OUT/(name+'.svg');parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">']
  for a in self.ops:
   op=a['op'];f=a.get('fill') or 'none';st=a.get('stroke') or 'none';sw=a.get('width',1)
   if op=='rect':parts.append(f'<rect x="{a["x"]}" y="{a["y"]}" width="{a["w"]}" height="{a["h"]}" fill="{f}" stroke="{st}" stroke-width="{sw}"/>')
   elif op=='text':parts.append(f'<text x="{a["x"]}" y="{a["y"]+a["size"]}" font-family="Arial,sans-serif" font-size="{a["size"]}" font-weight="{700 if a["bold"] else 400}" fill="{f}">{html.escape(a["text"])}</text>')
   elif op=='line':
    dash=' stroke-dasharray="'+','.join(map(str,a['dash']))+'"' if a['dash'] else ''
    parts.append(f'<line x1="{a["x"]}" y1="{a["y"]}" x2="{a["x2"]}" y2="{a["y2"]}" stroke="{st}" stroke-width="{sw}"{dash}/>')
   elif op=='polygon':
    pts=' '.join(f'{x},{y}' for x,y in a['points']);parts.append(f'<polygon points="{pts}" fill="{f}" stroke="{st}" stroke-width="{sw}"/>')
   else:parts.append(f'<circle cx="{a["x"]}" cy="{a["y"]}" r="{a["r"]}" fill="{f}" stroke="{st}" stroke-width="{sw}"/>')
  path.write_text('\n'.join(parts+['</svg>'])+'\n')
# Definitions are operational definitions for this project's tests, not new source measurements.
DEFINITIONS={
'Timber':[
 ('Repeatability','How closely independent, nominally identical coupons reproduce water uptake and the curvature–time response under the same conditions. Compare scatter or coefficient of variation across coupons; cycling the same coupon is a separate reversibility test.'),
 ('Wood / bond integrity','Whether the wood and the glue joint between the active and restrictive timber plies remain intact during wetting and bending: no cracking, splitting or delamination. This is separate from the paste–timber adhesion criterion.'),
 ('Preparation control','Whether species, stock/board, veneer thickness, grain and growth-ring orientation, initial wood moisture and glue application can be recorded and held consistent. Better control makes a material comparison easier to interpret.'),
 ('Procurement','Whether suitable stock can be obtained in time, in the required species, grade, thickness and quantity, at an acceptable delivered cost. It includes batch traceability and preparation effort; it is not a physical wood property.')],
'Clay and Earth':[
 ('Workability','How readily a wet paste can be mixed, spread, pumped or extruded with the intended tool, while producing a continuous deposit and maintaining contact. Record consistency/spread and extrusion behaviour rather than judging by water content alone.'),
 ('Wet stability','Whether the fresh deposit holds its footprint and thickness after placement without slumping, sliding or squeezing out. It also includes resistance to a defined indentation or fibre line load before drying; it is not dry compressive strength.'),
 ('Recipe control','Whether dry constituents, water basis, initial feedstock moisture, grading, mixing/resting steps and batch can be specified and reproduced. A commercial product can have repeatable preparation even when its internal formulation is proprietary.'),
 ('Paste–wood adhesion','For this thesis, adhesion means the bond between the clay/earth paste and the timber surface: does contact survive shaping, drying and the intended moisture cycle? Internal strength within the paste is cohesion, not adhesion. Bond between deposited paste layers is an additional interface to test separately. Existing supplier adhesion numbers refer to their test substrates and must not be relabelled as measured raw-wood adhesion.')],
'Fiber':[
 ('Shape-lock evidence','Evidence that a fibre–anchor–binder system retains the intended timber curvature after shaping, release and the declared moisture cycle. Measure curvature drift relative to an unlocked control. Fibre strength alone does not establish a successful shape lock.'),
 ('Handling / reuse','Whether a strand can be fed, tensioned and wound without tangling, fraying or damage, and whether it can be removed and used again with acceptable retained condition. Format, twist, sizing and any binder affect this.'),
 ('Procurement','Availability of a defined fibre product with known linear density (tex), twist/strand construction, sizing, quantity, delivered cost and lead time. Rope diameter alone does not establish equal amounts of reinforcement.'),
 ('Wrapped-beam bending strength','The bending strength of the entire timber–clay–fibre beam specimen tested in Embraced Wood. It is an assembly measurement, not the tensile strength or breaking load of a fibre strand. Those values must not be used interchangeably.'),
 ('Anchor slip','Relative movement of the strand at a fixing point or around an edge under tension. Slipping can release pretension even without fibre breakage. Compare relative displacement and retained tension for the actual anchor geometry and surface.')]
}
allrows=[]
for family,p in D['profiles'].items():
 mats=p['materials'];count=len(mats);h=max(1080,520+max(0,count-3)*40)
 q=Canvas(1800,h);q.text(35,20,f'{family} — all {count} material records',28,bold=True)
 q.text(35,66,'Bold outlines + distinct symbols: selected three. Thin patterned outlines: other records in the material register.',17,GRAY)
 cx,cy=650,510;rs=[70,150,230,310];n=len(p['ids'])
 def pt(i,r):a=-math.pi/2+i*2*math.pi/n;return cx+r*math.cos(a),cy+r*math.sin(a)
 for r in rs:
  for i in range(n):q.line(*pt(i,r),*pt((i+1)%n,r))
 for i,label in enumerate(p['labels']):
  q.line(cx,cy,*pt(i,rs[-1]));x,y=pt(i,390)
  for k,line in enumerate(textwrap.wrap(label,20)):
   side=math.cos(-math.pi/2+i*2*math.pi/n)
   labelx=x+8 if side>0.85 else x-len(line)*8.5-8 if side<-.85 else x-len(line)*4.5
   q.text(labelx,y-10+k*22,line,17)
 for code,r in zip(['U','C','O','N'],rs):q.text(cx+r*.7+7,cy-r*.7-10,code,14,GRAY)
 styles=[];sel=0;other=0
 for m in mats:
  if m['selected']:style=SELECTED[sel];sel+=1
  else:
   style=dict(color='#e78db5',width=1.5,dash=DASHES[other%len(DASHES)],shape=SHAPES[(other//len(DASHES))%len(SHAPES)]);other+=1
  styles.append(style)
 # Draw thin pink alternatives, then a shared halo pass and bold pink selected styles.
 # Coincident selected dashed paths reveal the earlier solid path through their gaps.
 ordered=sorted(range(count),key=lambda j:mats[j]['selected'])
 for j in ordered:
  if mats[j]['selected']:continue
  m=mats[j];style=styles[j];pts=[pt(i,rs[D['classes'][code]]) for i,code in enumerate(m['codes'])]
  for i in range(n):q.line(*pts[i],*pts[(i+1)%n],style['color'],style['width'],style['dash'])
  for (x,y),code in zip(pts,m['codes']):q.marker(x,y,style['color'],3.2,style['shape'],code=='U')
 for j in ordered:
  if not mats[j]['selected']:continue
  pts=[pt(i,rs[D['classes'][code]]) for i,code in enumerate(mats[j]['codes'])]
  for i in range(n):q.line(*pts[i],*pts[(i+1)%n],'#ffffff',styles[j]['width']+3)
 for j in ordered:
  if not mats[j]['selected']:continue
  m=mats[j];style=styles[j];pts=[pt(i,rs[D['classes'][code]]) for i,code in enumerate(m['codes'])]
  for i in range(n):q.line(*pts[i],*pts[(i+1)%n],style['color'],style['width'],style['dash'])
  for (x,y),code in zip(pts,m['codes']):q.marker(x,y,style['color'],5.5,style['shape'],code=='U')
 q.text(1190,105,'SELECTED FOR TESTING',14,'#d90067',True)
 for j,(m,style) in enumerate(zip(mats,styles)):
  y=145+j*40+(55 if j>=3 else 0)
  if j==3:q.text(1190,y-33,'OTHER MATERIAL RECORDS',14,GRAY,True)
  q.line(1190,y+8,1240,y+8,style['color'],style['width'],style['dash']);q.marker(1215,y+8,style['color'],5,style['shape'])
  for k,line in enumerate(textwrap.wrap(m['label'],48)):q.text(1256,y-4+k*19,line,17,INK,m['selected'])
  for id,code in zip(p['ids'],m['codes']):allrows.append(dict(family=family,material=m['label'],selected=m['selected'],criterion=id,title=CR[id]['title'],evidence_class=code,source_ids=','.join(m['sources']),scope=m['scope']))
 q.text(35,h-105,'Evidence rings: U unavailable · C related context / preparation · O qualitative observation · N reported numeric result.',16,GRAY)
 q.text(35,h-76,'Profiles encode evidence coverage, not material performance. Coincident paths have the same evidence categories.',15,GRAY)
 q.text(35,h-47,D['scope_notes'][family],14,GRAY)
 q.save(family.lower()+'-spiderweb')
with (OUT/'evidence-profiles.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(allrows[0]));w.writeheader();w.writerows(allrows)
# Remove only superseded individual profiles generated by the previous version.
for pattern in ['*-spiderweb-*.svg','*-spiderweb-*.png','*-spiderweb-*.drawing.json']:
 for path in OUT.glob(pattern):path.unlink()
note=['# Material spiderweb plots','Each plot includes **all materials currently represented in the vault**, rather than all materials that exist globally. This gives 7 timber records, 8 clay bodies/mixtures, 19 earth formulations and 7 fibre resources. The Type 209 control and its proposed C1 record are grouped to avoid duplicating the same feedstock; modified B128 and unchamotted B128 remain separate.','**Selected three:** bold pink solid/circle, dashed/square and dotted/triangle paths. Other records use thinner pale-pink patterned paths with different symbols. Coincident profiles mean the same evidence coding, not the same physical behaviour.','**Evidence rings, not performance scores:** U unavailable, C related context/preparation, O qualitative observation, N reported numeric result. A larger area is not a better material. Unknowns remain unknown. Numeric results may be from another specimen or process; the scope notes identify those limits.','[Criterion source register](Material-Selection-Criteria.md) · [Raw profiles](../data/material-spiderweb.json) · [Profile CSV](../Figures/material-spiderweb/evidence-profiles.csv)','Research relevance has been removed from the timber and fibre axes. Source provenance remains in the notes; it is not a material-performance criterion.']
for family,p in D['profiles'].items():
 note+=['## '+family,'![[Figures/material-spiderweb/'+family.lower()+'-spiderweb.svg]]',D['scope_notes'][family]]
 table=['| Material record | Selected | Sources |','| --- | --- | --- |']
 for m in p['materials']:table.append('| '+m['label']+' | '+('Yes' if m['selected'] else 'No')+' | '+(', '.join(m['sources']) or 'No candidate-specific measurement extracted')+' |')
 note.append('\n'.join(table))
 for m in p['materials']:
  if m['scope']:note.append('**'+m['label']+':** '+m['scope'])
note+=['## Meaning of the criteria']
for family,defs in DEFINITIONS.items():
 note+=['### '+family,'\n'.join(['| Term | Meaning in this project |','| --- | --- |']+['| '+a+' | '+b+' |' for a,b in defs])]
note+=['## Sources and interpretation','Additional materials are summarized from the existing vault study notes; they have not all undergone a newly matched full-text property extraction. Straw categories overlap botanically and remain distinct here because their documented form or specificity differs. Hemp shiv, chopped straw and dispersed cellulose are material resources, not interchangeable continuous winding products. Fired clay systems are included as comparators, not recommended wet timber pastes.']
for sid,s in D['source_register'].items():note.append(f'- **{sid}** — [{s["title"]}]({s["url"]}). {s["locator"]}.')
(ROOT/'material literature review/Material-Spiderweb-Plots.md').write_text('\n\n'.join(note)+'\n')
print('Generated four all-material comparison charts; selected three are distinguished by colour, pattern, symbol and width.')
