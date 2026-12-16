from pathlib import Path
out=Path(__file__).resolve().parents[1]/'Figures/experiment-plan'
B='#2A00FF';E='#4C191B';W='#BCE8FF';P='#FF0099';K='#191919';G='#56565D'
a=[];labels=[]
def rect(x,y,w,h,c):a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
def text(x,y,s,z=21,c=K,b=400,align='start'):labels.append(f'<text x="{x}" y="{y}" font-family="Helvetica Neue" font-weight="{b}" font-size="{z}" fill="{c}" text-anchor="{align}">{s}</text>')
def panel(x,y,w,h):
 rect(x,y,w,h,B)
 rect(x,y+h*.68,w,1.3,'#B1A5FF')
def patch(x,y,w,h,c):
 rect(x-1.5,y-1.5,w+3,h+3,'white')
 rect(x,y,w,h,c)
def water(x,y,r):
 for j in [-1,0,1]:a.append(f'<circle cx="{x+j*43}" cy="{y}" r="{r}" fill="{W}"/>')
for i,(c,l) in enumerate([(B,'Beech bilayer'),(E,'Wet clay / earth'),(W,'Water content')]):
 x=35+i*235;rect(x,16,19,19,c);text(x+30,33,l,21)
text(1760,33,'Test sequence   /   Schematic levels',20,G,400,'end')
rect(35,59,1725,1.5,'#CECED2')
for x in [600,1195]:rect(x,95,1.5,591,'#D6D6D9')
for col,(title,rows,note) in enumerate([
 ('Layer thickness',[('Timber thickness','Tt','Fixed paste thickness'),('Paste thickness','Tc','Selected timber thickness')],'Keep the timber layer ratio and footprint fixed.'),
 ('Moisture content',[('Initial timber moisture','Mt','Fixed paste water content'),('Paste water content','Mc','Fixed timber moisture')],'Keep both layer thicknesses fixed.'),
 ('Deposition',[('Position','L','Move the same band'),('Pattern','P','Redistribute the paste')],'Match wet mass, thickness and contact area.')]):
 x=35+col*595
 text(x,134,'0'+str(col+1),42,P,700);text(x+74,134,title,38,K,700)
 for row,(name,key,fix) in enumerate(rows):
  y=194+row*225
  text(x,y,key,25,P,700);text(x+59,y,name,25,K,600)
  text(x+59,y+31,fix,20,G)
  for j in range(3):
   u=x+6+181*j;v=y+172
   if col==0:
    t=[22,44,66][j] if not row else 44
    e=40 if not row else [20,40,60][j]
    panel(u,v-t,148,t);rect(u,v-t-e,148,e,E)
   elif col==1:
    panel(u,v-54,148,54);rect(u,v-108,148,54,E)
    water(u+74,v-(81 if row else 27),[5,10,16][j])
   else:
    v-=94
    rect(u,v,148,80,B)
    if not row:patch(u+[9,50,91][j],v+10,48,60,E)
    elif j==0:patch(u+50,v+10,48,60,E)
    else:
     for k in range(4):
      for h in range(2):patch(u+([8,46,84,122][k] if j==1 else 57+22*k),v+6+38*h,18,20,E)
    text(u+74,v+110,(['Left','Centre','Right'] if not row else ['Band','Distributed','End cluster'])[j],18,G,400,'middle')
 text(x,673,note,21,G)
rect(35,710,1725,1.5,'#CECED2')
text(35,762,'MEASURE',21,P,700)
for i,l in enumerate(['Timber water uptake','Curvature over time','Cracking and adhesion']):
 x=255+525*i;text(x,763,l,26,K,600)
 if i<2:
  u=x+365
  a.append(f'<path d="M{u} 754h80m-12 -9l12 9 -12 9" stroke="{P}" stroke-width="2.5" fill="none"/>')
for n,txt in [('three-phases',labels),('three-phases-no-text',[])]:
 (out/(n+'.svg')).write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="800" viewBox="0 0 1800 800">'+''.join(a+txt)+'</svg>')
