from pathlib import Path
import math,csv,html
root=Path(__file__).resolve().parents[1]/'Figures/material-spiderweb'
data=list(csv.reader((root/'evidence-profiles.csv').open()))[1:]
pink='#FF0099'
for timber in [True,False]:
 group='Timber' if timber else 'Earth'
 profiles={}
 for g,m,b,i,n,v,*_ in data:
  if g==group and b=='True':profiles.setdefault(m,[]).append(v)
 labels=['Beech','Spruce','Pine'] if timber else ['ClayTec 13.555','ClayTec Fein 06','Local clay-rich earth']
 rows=[
 ('Moisture uptake','How much water enters the wood from wet earth?'),
 ('Response time','How quickly does the timber bend?'),
 ('Bending response','How far does it bend as moisture changes?'),
 ('Repeatability','Do different boards bend consistently?'),
 ('Bond integrity','Do the wood and glue lines stay intact?'),
 ('Moisture cycles','Does the shape recover after repeated wetting?'),
 ('Sample preparation','Can we prepare comparable specimens?'),
 ('Supply and effort','What are the cost, lead time and preparation needs?')] if timber else [
 ('Water transfer','How much water reaches the wood?'),
 ('Contact time','How fast and for how long does water transfer?'),
 ('Water content','How much water is available in the mix?'),
 ('Workability','Can we apply an even layer?'),
 ('Wet stability','Does it hold its shape under pressure?'),
 ('Dry strength','What loads can the dried material carry?'),
 ('Shrinkage','How much does it shrink or crack as it dries?'),
 ('Adhesion','Does the earth stay bonded to the wood?'),
 ('Bending compatibility','Can the timber bend with the earth in place?'),
 ('Moisture cycles','Does the layer survive repeated wetting?'),
 ('Mix consistency','Can we reproduce the same composition?'),
 ('Supply and effort','What are the cost, lead time and preparation needs?')]
 N=len(rows)
 assert len(profiles)==3 and all(len(p)==N for p in profiles.values())
 a=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="940" viewBox="0 0 1600 940">']
 def t(x,y,s,z=21,c='#141414',w=400,anchor='start'):
  a.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Helvetica Neue" font-weight="{w}" font-size="{z}" fill="{c}">{html.escape(s)}</text>')
 def line(x,y,X,Y,c='#D6D6DA'):
  a.append(f'<path d="M{x} {y}L{X} {Y}" stroke="{c}" stroke-width="1.5"/>')
 def pt(i,r):
  q=i*math.tau/N
  return 337+r*math.sin(q),445-r*math.cos(q)
 def dot(x,y,v):
  f={'U':'white','N':pink,'C':'#53535B','O':'#FF95CC'}[v]
  a.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{f}" stroke="{("#98989F" if v=="U" else "white")}" stroke-width="2"/>')
 t(48,65,group+' selection',47,w=700)
 t(48,111,'Which wood bends reliably when wet earth supplies moisture?' if timber else 'Which earth mix can wet the timber, follow its bend and stay intact as it dries?',29)
 line(48,140,1550,140)
 for j,(r,l) in enumerate(zip([231,163,95],labels)):
  pts=' '.join('%g,%g'%pt(i,r) for i in range(N))
  a.append(f'<polygon points="{pts}" fill="none" stroke="#B6B6BE" stroke-width="2"/>')
  t(60,762+30*j,['OUTER','MIDDLE','INNER'][j],17,'#64646B',700)
  t(178,762+30*j,l,22,w=600)
 for i,(name,question) in enumerate(rows):
  line(*pt(i,58),*pt(i,247))
  x,y=pt(i,274);t(x,y+7,f'{i+1:02}',21,w=700,anchor='middle')
  for r,p in zip([231,163,95],profiles.values()):dot(*pt(i,r),p[i])
  y=191+i*(76 if timber else 51)
  t(665,y,f'{i+1:02}',21,pink,700)
  t(722,y,name,21,w=700)
  t(982,y,question,21)
  if i<N-1:line(665,y+(41 if timber else 18),1550,y+(41 if timber else 18),'#E6E6E9')
 t(337,452,group.upper(),19,w=700,anchor='middle')
 t(665,806,'Next test',22,pink,700)
 t(790,806,'Measure water uptake and bending in matched boards.' if timber else 'Measure water transfer during bending for all three mixes.',22,w=600)
 line(48,846,1550,846)
 t(48,897,'Evidence for each criterion',22,w=700)
 for x,k,v in [(382,'N','Numerical result'),(625,'O','Observation'),(835,'C','Related evidence'),(1090,'U','No comparable data')]:
  dot(x,890,k);t(x+24,897,v,21)
 t(1550,897,'No performance scores',17,'#626267',400,'end')
 (root/'selection'/(group.lower()+'.svg')).write_text(''.join(a)+'</svg>')
