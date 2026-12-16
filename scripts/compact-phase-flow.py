from pathlib import Path
out=Path(__file__).resolve().parents[1]/'Figures/experiment-plan/compact'
widths=[34]*6
# Outcome indices from top to bottom. Schematic connections, no measured weights.
outcomes=['Water uptake','Curvature rate','Peak curvature','Bending distribution','Interface slip','Crack opening','Residual curvature','Creep']
links=[[1,2],[0,1],[3],[2,4],[0,4,5],[5,6,7]]
for active in (False,True):
 a=['<svg xmlns="http://www.w3.org/2000/svg" width="1536" height="864" viewBox="0 0 1536 864">']
 for j in [5,4,3,2,1,0]:
  w=widths[j]*2
  col=['#FF0099','#2A00FF','#4C191B'][j] if active and j<3 else '#BCC2CA'
  start=228+2*sum(widths[:j])
  a.append(f'<rect x="22" y="{start}" width="13" height="{w}" fill="{col}" opacity="1"/>')
  for h,k in enumerate(links[j]):
   y=start+w*h/len(links[j])
   z=432+1.09*(y-432)
   b=z+1.09*w/len(links[j])
   e=25+116*k
   m=525+32*h+9*j
   u=795+85*((j+h)%3)
   v=1190+55*((2*j+h)%4)
   d=f'M47 {y} H170 C280 {y} 310 {z} 405 {z} H{m} C{u} {z} {v} {e-.85} 1514 {e-.85} V{e+.85} C{v} {e+.85} {u} {b} {m} {b} H405 C310 {b} 280 {y+w/len(links[j])} 170 {y+w/len(links[j])} H47Z'
   values=[(0,.35),(22,.85-h*.24),(43,.70-h*.16),(62,.38+h*.16),(86,.92),(100,.42)] if active and j<3 else [(0,.25),(23,.61-h*.16),(60,.29),(87,.60),(100,.25)]
   palette=['#FF0099','#2A00FF','#4C191B']
   contributors=[palette[r] for r in range(3) if k in links[r]]
   tip=col
   if active and j<3 and len(contributors)>1:
    tip='#'+''.join('%02X'%round((sum(int(c[b:b+2],16)**2 for c in contributors)/len(contributors))**.5) for b in (1,3,5))
   stops=''.join(f'<stop offset="{s}%" stop-color="{tip if s>=86 else col}" stop-opacity="{o}"/>' for s,o in values)
   a.append(f'<defs><linearGradient id="r{j}{h}">{stops}</linearGradient></defs><path d="{d}" fill="url(#r{j}{h})"/>')
 (out/(('phases-01-03' if active else 'phases-grey')+'-16x9.svg')).write_text(''.join(a)+'</svg>')

from pathlib import Path
out=Path(__file__).resolve().parents[1]/'Figures/experiment-plan/compact'
phases=['Layer thickness','Moisture content','Deposition layout','Coverage and timing','Material interaction','Material ageing']
outcomes=['Water uptake','Curvature rate','Peak curvature','Bending distribution','Interface slip','Crack opening','Residual curvature','Creep under load']
for active in (False,True):
 name=('phases-01-03' if active else 'phases-grey')+'-16x9'
 src=(out/(name+'.svg')).read_text().split('>',1)[1].split('</svg>')[0]
 a=['<svg xmlns="http://www.w3.org/2000/svg" width="2352" height="1080" viewBox="0 0 2352 1080">',f'<g transform="translate(456 108)">{src}</g>']
 def text(x,y,s,size=24,c='#202129',w=500,anchor='start'):
  a.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Helvetica Neue" font-weight="{w}" font-size="{size}" fill="{c}">{s}</text>')
 text(448,293,'EXPERIMENTAL PHASES',19,'#777B84',700,'end')
 text(2002,76,'PROPOSED MEASUREMENTS',19,'#777B84',700)
 for j,y in enumerate(range(370,711,68)):
  c=['#FF0099','#2A00FF','#4C191B'][j] if active and j<3 else '#848993'
  headline=y+8
  text(104,headline,'0'+str(j+1),25,c,700)
  text(448,headline,phases[j],23,c,700,'end')
  if j<3:
   lines=[['Vary timber thickness (Tt) · Fix earth (Te)','Vary earth thickness (Te) · Fix timber (Tt)'],['Initial timber moisture (Mt)','Earth water content (Me)'],['Earth deposition position (L)','Earth deposition pattern (P)'],['Area covered at fixed earth thickness','Apply flat, during bending or near target']][j]
   x=[103,605,955][j]
   text(x,824,'0'+str(j+1)+'   '+phases[j],22,c,600)
   for k,line in enumerate(lines):text(x,865+k*31,line,21,'#373944' if active else '#858994',400)
 for j,l in enumerate(outcomes):text(2002,141+j*116,l,25,'#22232A' if active and j in [0,1,2,3] else '#848993')

 text(1176,68,'Each ribbon connects a test to a proposed measurement.',24,'#575B64',400,'middle')
 (out/(name+'-labelled.svg')).write_text(''.join(a)+'</svg>')
