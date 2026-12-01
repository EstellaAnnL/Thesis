#!/usr/bin/env python3
"""Rebuild sourced static SVG plots and Obsidian evidence notes using Python stdlib.
No imputed measurements or numerical suitability scores are generated.
"""
from pathlib import Path
import json, csv, html, textwrap
ROOT=Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/'data/material-criteria.json').read_text())
OUT=ROOT/'Figures/material-criteria';OUT.mkdir(parents=True,exist_ok=True)
BLACK='#202023';PINK='#ed297b';GRAY='#76767f';LIGHT='#e5e5e9';WHITE='#ffffff'
def wrap(s,n=84):return textwrap.wrap(s,n,break_long_words=False,break_on_hyphens=False) or ['']
class Plot:
 def __init__(self,w=1200,h=840):self.w=w;self.h=h;self.ops=[];self.rect(0,0,w,h,WHITE)
 def rect(self,x,y,w,h,fill=WHITE,stroke=None):self.ops.append(dict(op='rect',x=x,y=y,w=w,h=h,fill=fill,stroke=stroke))
 def line(self,x,y,x2,y2,stroke=LIGHT,width=1):self.ops.append(dict(op='line',x=x,y=y,x2=x2,y2=y2,stroke=stroke,width=width))
 def circle(self,x,y,r=6,fill=PINK,stroke=None,width=1):self.ops.append(dict(op='circle',x=x,y=y,r=r,fill=fill,stroke=stroke,width=width))
 def text(self,x,y,text,size=18,color=BLACK,bold=False):self.ops.append(dict(op='text',x=x,y=y,text=str(text),size=size,fill=color,bold=bold))
 def lines(self,x,y,text,n=85,size=18,color=BLACK,bold=False):
  for i,s in enumerate(wrap(text,n)):self.text(x,y+i*(size+7),s,size,color,bold)
 def save(self,path):
  xml=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">']
  for a in self.ops:
   op=a['op'];f=a.get('fill','none') or 'none';st=a.get('stroke') or 'none'
   if op=='rect':xml.append(f'<rect x="{a["x"]}" y="{a["y"]}" width="{a["w"]}" height="{a["h"]}" fill="{f}" stroke="{st}"/>')
   elif op=='line':xml.append(f'<line x1="{a["x"]}" y1="{a["y"]}" x2="{a["x2"]}" y2="{a["y2"]}" stroke="{st}" stroke-width="{a["width"]}"/>')
   elif op=='circle':xml.append(f'<circle cx="{a["x"]}" cy="{a["y"]}" r="{a["r"]}" fill="{f}" stroke="{st}" stroke-width="{a["width"]}"/>')
   else:xml.append(f'<text x="{a["x"]}" y="{a["y"]+a["size"]}" font-family="Arial, sans-serif" font-size="{a["size"]}" font-weight="{700 if a["bold"] else 400}" fill="{f}">{html.escape(a["text"])}</text>')
  path.write_text('\n'.join(xml+['</svg>'])+'\n')

def figure(p):
 q=Plot(1000,480)
 q.text(24,16,p['title'],22,bold=True)
 q.lines(24,52,p['metric'],n=112,size=14,color=GRAY)
 if p['kind']=='evidence':
  cats=['Observed','Related','Missing'];xs=[290,390,490]
  for x,label in zip(xs,cats):q.text(x-27,96,label,13,GRAY)
  for i,r in enumerate(p['rows']):
   y=146+i*46
   q.lines(24,y-12,r['label'],n=26,size=15)
   q.line(265,y,510,y,LIGHT)
   idx={'Numeric':0,'Observation':0,'Indirect':1,'Preparation':1,'Missing':2}[r['status']]
   q.circle(xs[idx],y,5,WHITE if idx==2 else PINK,GRAY if idx==2 else None,1.2)
   q.lines(550,y-12,r['note'],n=54,size=14,color=GRAY)
 else:
  import math
  x0=260;x1=900;y0=104;y1=358
  raw=p['maximum']/4; power=10**math.floor(math.log10(raw))
  step=next(k*power for k in [1,2,2.5,5,10] if k*power>=raw)
  maximum=math.ceil(p['maximum']/step)*step
  for i in range(round(maximum/step)+1):
   v=step*i;x=x0+(x1-x0)*v/maximum;q.line(x,y0,x,y1)
   q.text(x-8,367,f'{v:g}',13,GRAY)
  q.text(x0,391,p['unit'],14,GRAY)
  for i,r in enumerate(p['rows']):
   y=140+i*46;q.lines(24,y-13,r['label'],n=27,size=15)
   if r['status']=='Missing':q.text(x0,y-10,'Not available',14,GRAY);continue
   a=float(r['value']);x=x0+(x1-x0)*a/maximum
   if p['kind']=='numeric':q.line(x0,y,x,y,PINK,3);q.circle(x,y,5);q.text(x+10,y-11,f'{a:g}',16,bold=True)
   else:
    b=float(r['end']);xb=x0+(x1-x0)*b/maximum
    q.line(x,y,xb,y,PINK,3);q.circle(x,y,5,WHITE,PINK,1.5);q.circle(xb,y,5)
    if a==b:q.text(x+10,y-11,f'{a:g}',16,bold=True)
    else:
     q.text(x-12,y-27,f'{a:g}',14,color=GRAY)
     q.text(xb-10,y+10,f'{b:g}',16,bold=True)
 caveats={
 'T01':'28-day slab endpoints; species unverified. Not veneer transfer kinetics.',
 'T03':'Beech drying at 35% RH, 20 °C. Different layer ratios; not a species comparison.',
 'P01':'28-day endpoints. Wood and earth moisture bases differ; no water mass balance is implied.',
 'P03':'Different products and applications. Added water does not measure water delivered to wood.',
 'P06':'Dry supplier compression tests; not wet strength or strength of the combined actuator.',
 'P07':'Unmodified products; different supplier procedures. Not measured values for the proposed recipes.',
 'P08':'Supplier substrate tests; adhesion to moving raw veneer remains unverified.',
 'F01':'Preliminary beam tests; unreplicated. Not fibre tensile strength; strand formats differ.'}
 if p['kind']=='evidence':
  foot='Related = different setup or preparation evidence. Missing = not extracted for this comparison.'
 else:foot=caveats[p['id']]
 q.lines(24,432,foot,n=145,size=12,color=GRAY)
 q.text(24,459,p['id']+'  ·  Sources: '+', '.join(p['sources']),11,GRAY)
 q.save(OUT/(p['id']+'.svg'))
 return q
allfigs={p['id']:figure(p) for p in DATA['plots']}
# Compact contact sheets; individual files remain the primary deliverables.
for family in ['Timber','Clay and Earth','Fiber']:
 group=[p for p in DATA['plots'] if p['family']==family];scale=.5;cols=2;rows=(len(group)+cols-1)//cols
 q=Plot(1040,70+rows*255)
 q.text(20,14,family+' — simple plots',24,bold=True)
 for i,p in enumerate(group):
  x=10+(i%cols)*520;y=60+(i//cols)*255
  for op in allfigs[p['id']].ops:
   a=dict(op)
   for key in ['x','x2']:
    if key in a:a[key]=x+a[key]*scale
   for key in ['y','y2']:
    if key in a:a[key]=y+a[key]*scale
   for key in ['w','h','r','size','width']:
    if key in a:a[key]*=scale
   q.ops.append(a)
 q.save(OUT/(family.lower().replace(' ','-')+'-atlas.svg'))
# Export all plotting observations, retaining missing values as blanks, never zeros.
with (OUT/'observations.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['criterion','family','metric','material_or_configuration','evidence_status','value','end_or_upper','unit','source','context'])
 for p in DATA['plots']:
  for r in p['rows']:w.writerow([p['id'],p['family'],p['metric'],r['label'],r['status'],r.get('value') if r.get('value') is not None else '',r.get('end') if r.get('end') is not None else '',p['unit'],r.get('source') or ','.join(p['sources']),r['note']])
# Obsidian index contains a figure and conclusion for every criterion, plus source register.
note=['# Material selection criteria and evidence plots','Updated 1 December 2026. **28 criteria: 8 timber, 12 clay/earth and 8 fibre.** The current order is a proposed test sequence, not a fully measured performance ranking. This register makes both the reasons already used and the unresolved validation criteria explicit.','[Selection conclusion](Material-Review-Conclusion.md) · [Experimental evidence](Experimental-Evidence.md) · [Plot data](../data/material-criteria.json) · [CSV observations](../Figures/material-criteria/observations.csv)',
'## How to read the plots','Numeric plots reproduce reported values with units and source IDs. Categorical plots distinguish measurements, observations, related context/preparation and missing comparable evidence. These categories are **evidence types, not ordinal material scores**. In categorical plots, hollow markers mean missing evidence, never zero performance. In endpoint plots, hollow/filled markers indicate initial/final values. No smooth curves are inferred from endpoint data. “Missing” refers to the current reviewed extraction, not all scientific literature.',
'Immediate gates: establish wood water uptake, measurable actuation and donor-to-wood transfer. Screening criteria decide whether that behaviour is repeatable and mechanically usable. Later gates concern cycling and locking. Evidence and feasibility guide experimental sequencing when performance is unresolved. No numerical weights or radar scores are assigned.',
'## What changes in the interpretation','Beech → spruce → pine remains the initial stock-testing sequence, but no paste-wetting speed ranking is established. Type 209 → FT-A 161 → B128 remains provisional; the supplier shrinkage figures apply to unmodified bodies, **not our sanded recipes**. ClayTec adhesive mortar → Fein 06 → local earth remains a structural screening order; a dry compression ranking is not a combined-actuator ranking. Jute → flax → sisal is a winding-test sequence; the preliminary wrapped-beam strengths differ from intrinsic strand tensile strengths.',
'Procurement and preparation burden includes availability, delivered cost, lead time and laboratory effort. These practical subcriteria have no matched dataset here and therefore do not justify a numerical ranking. Environmental performance and fire performance have not been used to rank this immediate shortlist; evaluating them would require a separately defined scope and evidence.',
'## Source register']
for sid,s in DATA['sources'].items():note.append(f'- **{sid}** — [{s["title"]}]({s["url"]}). {s["kind"]}; {s["locator"]}.')
for family in ['Timber','Clay and Earth','Fiber']:
 group=[p for p in DATA['plots'] if p['family']==family]
 note+=['## '+family, '\n'.join(['| Plot | Criterion | Role |','| --- | --- | --- |'] + [f'| [{p["id"]}](../Figures/material-criteria/{p["id"]}.svg) | {p["title"]} | {p["priority"]} |' for p in group])]
 for p in group:
  note += [f'### {p["id"]} — {p["title"]}',f'**Measure:** {p["metric"]}. **Role:** {p["priority"]}.',f'![[Figures/material-criteria/{p["id"]}.svg]]',f'**Finding for selection:** {p["conclusion"]}',f'**Limits:** {p["limits"]}', '**Sources:** '+', '.join(p['sources'])+'.']
(ROOT/'material literature review/Material-Selection-Criteria.md').write_text('\n\n'.join(note)+'\n')
print(f'Generated {len(DATA["plots"])} individual SVG plots, 3 atlases, observations CSV and Obsidian criterion register.')
