from pathlib import Path
out=Path(__file__).resolve().parents[1]/'Figures/experiment-plan'
widths=[60]*6
# Outcome indices from top to bottom. Schematic connections, no measured weights.
outcomes=['Water uptake','Curvature rate','Peak curvature','Bending distribution','Interface slip','Crack opening','Residual curvature','Creep']
links=[[0,2,3],[0,1,2],[1,2,6],[1,3,4],[0,4,5],[5,6,7]]
for active in (False,True):
 a=['<svg xmlns="http://www.w3.org/2000/svg" width="1536" height="864" viewBox="0 0 1536 864">']
 for j in [5,4,3,2,1,0]:
  w=widths[j]*2
  col=['#FF0099','#2A00FF','#4C191B'][j] if active and j<3 else '#BCC2CA'
  start=72+2*sum(widths[:j])
  a.append(f'<rect x="22" y="{start}" width="13" height="{w}" fill="{col}" opacity="1"/>')
  for h,k in enumerate(links[j]):
   y=start+w*h/3
   z=432+1.04*(y-432)
   b=z+1.04*w/3
   e=25+116*k
   m=420+45*h+18*j
   u=735+90*((j+h)%3)
   v=1130+70*((2*j+h)%4)
   d=f'M47 {y} H170 C280 {y} 310 {z} 405 {z} H{m} C{u} {z} {v} {e-.85} 1514 {e-.85} V{e+.85} C{v} {e+.85} {u} {b} {m} {b} H405 C310 {b} 280 {y+w/3} 170 {y+w/3} H47Z'
   values=[(0,.35),(22,.85-h*.11),(43,.70-h*.08),(62,.38+h*.08),(86,.92),(100,.42)] if active and j<3 else [(0,.25),(23,.61-h*.08),(60,.29),(87,.60),(100,.25)]
   palette=['#FF0099','#2A00FF','#4C191B']
   contributors=[palette[r] for r in range(3) if k in links[r]]
   tip=col
   if active and j<3 and len(contributors)>1:
    tip='#'+''.join('%02X'%round((sum(int(c[b:b+2],16)**2 for c in contributors)/len(contributors))**.5) for b in (1,3,5))
   stops=''.join(f'<stop offset="{s}%" stop-color="{tip if s>=86 else col}" stop-opacity="{o}"/>' for s,o in values)
   a.append(f'<defs><linearGradient id="r{j}{h}">{stops}</linearGradient></defs><path d="{d}" fill="url(#r{j}{h})"/>')
 (out/(('phases-01-03' if active else 'phases-grey')+'-16x9.svg')).write_text(''.join(a)+'</svg>')
