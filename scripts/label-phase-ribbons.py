from pathlib import Path
out=Path(__file__).resolve().parents[1]/'Figures/experiment-plan'
phases=['Layer thickness','Moisture content','Deposition layout','Coverage and timing','Material interaction','Material ageing']
outcomes=['Water uptake','Curvature rate','Peak curvature','Bending distribution','Interface slip','Crack opening','Residual curvature','Creep under load']
for active in (False,True):
 name=('phases-01-03' if active else 'phases-grey')+'-16x9'
 src=(out/(name+'.svg')).read_text().split('>',1)[1].split('</svg>')[0]
 a=['<svg xmlns="http://www.w3.org/2000/svg" width="2352" height="1080" viewBox="0 0 2352 1080">',f'<g transform="translate(456 108)">{src}</g>']
 def text(x,y,s,size=24,c='#202129',w=500,anchor='start'):
  a.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Helvetica Neue" font-weight="{w}" font-size="{size}" fill="{c}">{s}</text>')
 text(448,153,'EXPERIMENTAL PHASES',19,'#777B84',700,'end')
 text(2002,76,'PROPOSED MEASUREMENTS',19,'#777B84',700)
 for j,y in enumerate([240,360,480,600,720,840]):
  c=['#FF0099','#2A00FF','#4C191B'][j] if active and j<3 else '#848993'
  headline=y-26 if j<4 else y+8
  text(34,headline,'0'+str(j+1),25,c,700)
  text(448,headline,phases[j],27,c,700,'end')
  if j<4:
   lines=[['Vary timber thickness (Tt) · Fix earth (Te)','Vary earth thickness (Te) · Fix timber (Tt)'],['Initial timber moisture (Mt)','Earth water content (Me)'],['Earth deposition position (L)','Earth deposition pattern (P)'],['Area covered at fixed earth thickness','Apply flat, during bending or near target']][j]
   for k,line in enumerate(lines):text(448,y+9+k*30,line,21,'#373944' if active else '#858994',400,'end')
 for j,l in enumerate(outcomes):text(2002,141+j*116,l,25,'#22232A' if active and j in [0,1,2,3,6] else '#848993')
 a.append('<path d="M27 990H2325" stroke="#D3D7DE" stroke-width="1.5"/>')
 text(1176,1040,'Ribbons that meet at a tip share a proposed measurement.',24,'#575B64',400,'middle')
 (out/(name+'-labelled.svg')).write_text(''.join(a)+'</svg>')
