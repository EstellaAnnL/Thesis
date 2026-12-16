from pathlib import Path
import math,re
root=Path(__file__).resolve().parents[1]/'Figures/material-spiderweb'
out=root/'compact'
out.mkdir(exist_ok=True)
for name in ['timber','earth']:
 t=name=='timber'
 labels=['Water uptake','Response time','Bending','Repeatability','Bond integrity','Moisture cycles','Sample preparation','Supply &amp; effort'] if t else ['Water transfer','Contact time','Water content','Workability','Wet stability','Dry strength','Shrinkage','Adhesion','Bending compatibility','Moisture cycles','Mix consistency','Supply &amp; effort']
 mats=['Beech','Spruce','Pine'] if t else ['ClayTec 13.555','ClayTec Fein 06','Local clay-rich earth']
 src=(root/'selection'/(name+'.svg')).read_text()
 web=''.join(z for z in re.findall('<(?:polygon|circle|path) [^>]+/>',src) if not z.startswith('<path d="M665') and not z.startswith('<path d="M48') and 'cy="890"' not in z)
 assert web.count('<circle')==3*len(labels)
 for plain in [True,False]:
  w,h=(520,520) if plain else (1100,820)
  x,y=w/2,260 if plain else 347
  a=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g transform="translate({x-337} {y-445})">{web}</g>'
  def txt(X,Y,v,size=22,anchor='middle',weight=500):
   return f'<text x="{X}" y="{Y}" text-anchor="{anchor}" font-family="Helvetica Neue" font-weight="{weight}" font-size="{size}" fill="#151515">{v}</text>'
  if not plain:
   a+=txt(x,y+6,name.upper(),18,'middle',700)
   for i,v in enumerate(labels):
    r=math.tau*i/len(labels)
    dx=math.sin(r)
    a+=txt(x+275*dx,y-275*math.cos(r)+7,v,23,'middle' if abs(dx)<0.1 else 'start' if dx>0 else 'end',600)
   a+='<path d="M75 665H1025" stroke="#CCCCCC"/>'
   for j,m in enumerate(mats):
    X=[125,430,745][j]
    for k in range(3):
     a+=f'<circle cx="{X}" cy="709" r="{18-6*k}" stroke="{"#FF0099" if j==k else "#BBBBBB"}" stroke-width="{4 if j==k else 1.4}" fill="none"/>'
    a+=txt(X+32,716,m,21,'start',600)
   for X,v,c in zip([125,365,605,818],['Measured','Observed','Context','No data'],['#FF0099','#FF95CC','#53535B','white']):
    a+=f'<circle cx="{X}" cy="773" r="11" fill="{c}" stroke="{"#98989F" if c=="white" else c}"/>'+txt(X+24,780,v if v!='Measured' else 'Numerical',20,'start')
  (out/(name+('-bare' if plain else '')+'.svg')).write_text(a+'</svg>')
