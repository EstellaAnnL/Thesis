from pathlib import Path
out=Path(__file__).resolve().parents[1]/'Figures/experiment-plan'
a=[];t=[]
def txt(x,y,s,z=20,c='#17171B',w=500):
 t.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Helvetica Neue" font-size="{z}" fill="{c}" font-weight="{w}">{s}</text>')
def rect(x,y,w,h,c,o=1):
 a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" opacity="{o}"/>')
def path(d,c,w):
 a.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>')
G='#606570'
for i,(c,title,sub,rows) in enumerate([('#FF0099','Layer thickness','Timber thickness (Tt)','Earth thickness (Tc)'),('#2A00FF','Moisture content','Timber moisture (Mt)','Earth moisture (Mc)'),('#4C191B','Deposition layout','Earth position (L)','Pattern (P)')]):
 x=256+i*512
 txt(x,45,'E'+str(i+1),26,c,700)
 txt(x,91,title,33,'#16161A',700)
 txt(x+30,147,sub,21,G)
 n=3 if i<2 else 2
 step=125 if n==3 else 186
 for j in range(n):
  X=x+30+(j-(n-1)/2)*step
  txt(X,193,(['Tt','Mt'][i]+str(j+1)) if i<2 else ['L1  Surface','L2  Pocket'][j],19,c,700)
  for k in range(3):
   y=257+k*97
   if not j:txt(x-193,y+6,['Tc','Mc','P'][i]+str(k+1),19,c,700)
   if i==0:
    rect(X-43,y-9-8*k,86,9+8*k,c,.43)
    rect(X-43,y+2,86,9+8*j,c)
   if i==1:
    for side,v in [(-1,k),(1,j)]:
     rect(X-43,y-29 if side<0 else y+1,86,28,c,.48 if side<0 else .96)
     for b in [-1,0,1]:a.append(f'<circle cx="{X+24*b}" cy="{y+side*15}" r="{3.5+2.6*v}" fill="white"/>')
   if i==2:
    rect(X-71,y-4,142,32,c,.19)
    for h in range([1,2,4][k]):
     count=2**k
     W=84/count
     left=X-42-6*(count-1)+h*(W+12)
     rect(left,y-24 if not j else y-4,W,20,c)
   if j<n-1:rect(X+step/2,y-35,1,70,'#DFE1E5')
 txt(x+30,527,rows,20,G)
 txt(x,577,['Hold one layer fixed. Vary the other.','Pair each timber and earth moisture level.','Test each pattern on and in the timber.'][i],19,'#303039')
 target=768+(i-1)*35
 a.append(f'<defs><linearGradient id="g{i}" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" stop-color="{c}" stop-opacity=".2"/><stop offset="63%" stop-color="{c}" stop-opacity=".84"/><stop offset="100%" stop-color="{c}" stop-opacity=".48"/></linearGradient></defs>')
 a.append(f'<path d="M{x-64} 604 C{x-64} 682 {target-10} 649 {target-10} 724 H{target+10} C{target+10} 649 {x+64} 682 {x+64} 604Z" fill="url(#g{i})"/>')
for x in [512,1024]:rect(x,27,1,555,'#D6D9DF')
path('M686 726 Q768 788 850 726','#15151A',5)
txt(768,802,'Curvature over time',32,'#16161A',700)
txt(768,845,'Each cell represents one test combination. Levels and patterns are schematic.',18,G)
for suffix,text in [('',t),('-no-text',[])]:
 (out/('test-matrix'+suffix+'.svg')).write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1536" height="864" viewBox="0 0 1536 864">'+''.join(a+text)+'</svg>')
