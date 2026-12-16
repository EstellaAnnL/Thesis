from pathlib import Path
out=Path(__file__).resolve().parents[1]/'Figures/experiment-plan'
C=['#4C191B','#854B4D','#1E222B','#2A00FF','#FF0099','#E2449F']
A=[];T=[]
def p(d,c,w=0):
 A.append(f'<path d="{d}" fill="{c if not w else "none"}" stroke="{c if w else "none"}" stroke-width="{w}"/>')
def txt(x,y,s,z=23,w=500,c='#1E222B',align='middle'):
 T.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-family="Roboto, Helvetica Neue, Arial" font-weight="{w}" font-size="{z}" fill="{c}">{s}</text>')
txt(24,49,'Experimental schedule',30,700,align='start')
txt(24,88,'Proposed six-week pilot',21,400,'#566078','start')
for j,(stage,review) in enumerate(zip(['Layer thickness','Moisture content','Deposition'],['Select the layer thicknesses','Confirm repeatable bending','Compare curvature and cracking'])):
 x=390+j*480
 txt(x+240,48,f'0{j+1}   {stage}',26,700)
 p(f'M{x+3} 73h474',C[j*2],5)
 txt(x+240,869,review,21,600)
 p(f'M{x+469} 813l11 -11 11 11 -11 11Z',C[j*2+1])
for i in range(7):
 x=390+i*240
 p(f'M{x} 98V792','#CBD1DD' if i%2==0 else '#E5E8ED',1.5)
 if i<6:txt(x+120,130,'WEEK '+str(i+1),19,700,'#505A70')
for i,(l,k,n) in enumerate([('Timber thickness','Tt','Fixed paste thickness'),('Paste thickness','Tc','Selected timber thickness'),('Initial timber moisture','Mt','Fixed paste water content'),('Paste water content','Mc','Fixed timber moisture'),('Deposit position','L','Shift a single band'),('Deposit pattern','P','Equal contact area')]):
 x=510+i*240;y=206+i*105;c=C[i]
 txt(24,y-3,l,25,700,align='start');txt(24,y+27,n,20,400,'#566078','start')
 p(f'M390 {y}H1830','#E4E7ED',2)
 p(f'M{x-120} {y}c38 0 38 -37 120 -37s82 37 120 37c-38 0 -38 37 -120 37s-82 -37 -120 -37Z',c)
 txt(x,y+9,k,28,700,'white')
 if i<5:
  p(f'M{x+87} {y+19}v33h66v29', '#909AAA',2)
  p(f'M{x+146} {y+75}l7 8 7 -8','#909AAA',2)
txt(24,824,'Phase review',24,700,align='start')
p('M390 813H1819','#D9DEE7',1)
p('M24 902H1830','#D9DEE7',1.5)
txt(24,949,'Each condition',22,700,align='start')
txt(390,949,'At least 3 independent bending specimens     •     Separate moisture samples at 0, 1, 4 and 24 h (proposed)',22,400,align='start')
for suf,labels in [('',T),('-no-text',[])]:
 (out/('time-plan'+suf+'.svg')).write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1860" height="980" viewBox="0 0 1860 980">'+''.join(A+labels)+'</svg>')
