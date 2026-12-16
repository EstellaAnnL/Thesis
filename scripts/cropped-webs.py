from pathlib import Path
import math,json,html,textwrap
root=Path(__file__).resolve().parents[1]
out=root/'Figures/material-spiderweb/cropped'
out.mkdir(exist_ok=True)
data=json.loads((root/'data/material-spiderweb.json').read_text())
for family,base in [('Timber','#2A00FF'),('Earth','#4C191B')]:
 p=data['profiles'][family];n=len(p['ids'])
 def pt(i,r):
  a=i*math.tau/n
  return 585+r*math.sin(a),425-r*math.cos(a)
 a=[];labels=[]
 def poly(points,c,w,extra=''):
  s=' '.join('%.3f,%.3f'%xy for xy in points)
  a.append(f'<polygon points="{s}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" {extra}/>')
 def txt(x,y,l,size=17,c='#242428'):
  labels.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial" font-size="{size}" fill="{c}">{html.escape(l)}</text>')
 for r in [70,150,230,310]:poly([pt(i,r) for i in range(n)],'#DEDEE5',1)
 for i,l in enumerate(p['labels']):
  x,y=pt(i,310)
  a.append(f'<path d="M585 425L{x} {y}" stroke="#DEDEE5" fill="none"/>')
  x,y=pt(i,390)
  for j,line in enumerate(textwrap.wrap(l,20)):txt(x+95*math.sin(i*math.tau/n)**5,y+6+j*21,line)
 for r,v in zip([70,150,230,310],'UCON'):txt(600+r*.7,419-r*.7,v,14,'#767680')
 def top(m):return m['label'].startswith(('Beech','ClayTec Fein'))
 for m in sorted(p['materials'],key=top):
  pts=[pt(i,70+80*'UCON'.index(v)) for i,v in enumerate(m['codes'])]
  if not top(m):
   poly(pts,base,1.2,'stroke-dasharray="8 5" opacity=".35"')
   continue
  poly(pts,base,7)
  for (x,y),code in zip(pts,m['codes']):
   shape=f'circle cx="{x}" cy="{y}" r="8.5"' if family=='Timber' else f'rect x="{x-8.5}" y="{y-8.5}" width="17" height="17"'
   a.append(f'<{shape} fill="white" stroke="{base}" stroke-width="1.6"/>')
 for suffix,t in [('',labels),('-no-text',[])]:
  (out/(family.lower()+suffix+'.svg')).write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1170" height="870" viewBox="0 0 1170 870">'+''.join(a+t)+'</svg>')
