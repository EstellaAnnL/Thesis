from pathlib import Path
out=Path(__file__).resolve().parents[1]/'Figures/experiment-plan'
C=['#4C191B','#854B4D','#1E222B','#2A00FF','#FF0099','#E2449F']
X=[270,516,808,1054,1346,1592]
A=[];T=[]
def path(d,c,w=0):
 A.append(f'<path d="{d}" fill="{c if not w else "none"}" stroke="{c if w else "none"}" stroke-width="{w}" stroke-linejoin="round"/>')
def text(x,y,s,z=24,c='white',b=700):
 T.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Roboto, Helvetica Neue, Arial" font-weight="{b}" font-size="{z}" fill="{c}">{s}</text>')
path('M28 66H1834','#E3E6EB',4)
for i,l in enumerate(['Layer thickness','Moisture content','Deposition']):
 x=393+538*i
 text(x,37,f'0{i+1}   {l}',26,'#1E222B')
 path(f'M{x-197} 66h394',C[2*i],5)
 for j in [x-123,x+123]:path(f'M{j} 57v18','#1E222B',2)
 if i<2:path(f'M{x+269} 52V829','#E3E6EB',1.2)
for i in range(5):
 x=(X[i]+X[i+1])/2;y=150+124*i+62
 A.append(f'<defs><linearGradient id="g{i}" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="20%" stop-color="{C[i]}"/><stop offset="80%" stop-color="{C[i+1]}"/></linearGradient></defs>')
 path(f'M{x-44} {y-34}q23 10 23 25v18q0 15 -23 25h88q-23 -10 -23 -25v-18q0 -15 23 -25Z',f'url(#g{i})')
 path(f'M{x-7} {y-4}l7 8 7 -8','white',3)
for i,(l,s) in enumerate([('Timber thickness','Fixed paste thickness'),('Paste thickness','Selected timber thickness'),('Initial timber moisture','Fixed paste water content'),('Paste water content','Fixed timber moisture'),('Deposit position','Shift the same band'),('Deposit pattern','Band or equal-area pockets')]):
 x=X[i];y=150+i*124;c=C[i]
 a=max(28,x-475);b=min(1834,x+475)
 d=f'M28 {y-1.6}H{a} C{(a+x-170)/2} {y-1.6} {x-217} {y-51} {x} {y-51} S{b-100} {y-1.6} {b} {y-1.6} H1834v3.2H{b} C{b-100} {y+1.6} {x+217} {y+51} {x} {y+51} S{(a+x-170)/2} {y+1.6} {a} {y+1.6} H28Z'
 path(d,c)
 text(x+18,y-1,l,24);text(x+18,y+23,s,16,'white',400)
 A.append(f'<g transform="translate({x-143} {y})" stroke="white" stroke-width="2.4" fill="none" stroke-linejoin="round">')
 if i<2:A.append('<path d="M-16 -12h32v24h-32Z M-16 0h32"/><rect x="-16" y="'+('0' if not i else '-12')+'" width="32" height="12" fill="white"/>')
 elif i<4:A.append('<path d="M0 -17Q-24 12 0 15Q24 12 0 -17Z M-6 3q0 6 6 6"/>')
 elif i==4:A.append('<path d="M-17 0h34M-10 -7l-7 7 7 7M10 -7l7 7 -7 7M0 -13v26"/>')
 else:A.append(''.join(f'<rect x="{u}" y="{v}" width="9" height="9"/>' for u in [-12,3] for v in [-12,3]))
 A.append('</g>')
path('M28 853H1834','#E3E6EB',1.5)
text(931,901,'Timber water uptake      →      Curvature over time      →      Deposit integrity',24,'#1E222B',500)
for suf,labels in [('',T),('-no-text',[])]:
 (out/('ribbons'+suf+'.svg')).write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1862" height="930" viewBox="0 0 1862 930">'+''.join(A+labels)+'</svg>')
