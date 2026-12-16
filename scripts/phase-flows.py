from pathlib import Path
out=Path(__file__).resolve().parents[1]/'Figures/experiment-plan'
phases=['Layer thickness','Moisture content','Deposition layout','Coverage and timing','Material interaction','Material ageing']
tests=['Timber thickness   Tt','Earth thickness   Te','Initial timber moisture   Mt','Earth water content   Me','Deposition position   L','Deposition pattern   P','Area covered','Time of deposition','Earth-to-timber water transfer','Interface slip and opening','Curvature drift after humidity cycles','Creep under sustained load']
for active in (False,True):
 a=['<svg xmlns="http://www.w3.org/2000/svg" width="1340" height="880" viewBox="0 0 1340 880">']
 def txt(x,y,s,size=22,c='#80858C',align='start',w=400):
  a.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-family="Helvetica Neue" font-weight="{w}" font-size="{size}" fill="{c}">{s}</text>')
 for x,y,k in [(309,164,'P H A S E   P R I O R I T Y')]:
  txt(x,y,k,15,'#94989E','end' if x==309 else 'middle' if x==715 else 'start',600)
 def color(i):return ['#FF0099','#2A00FF','#4C191B'][i] if active and i<3 else '#C1C6CD'
 widths=[48,39,30,22,15,9]
 starts=[201+2*sum(widths[:j])+24*j for j in range(6)]
 for j in range(6):
  y=starts[j]+widths[j]+1;c=color(j)
  a.append(f'<rect x="326" y="{starts[j]}" width="7" height="{2*widths[j]+2}" fill="{c}"/>')
  txt(40,y+8,f'0{j+1}',22,c,'start',700)
  txt(309,y+8,phases[j],23,c if active and j<3 else '#999EA6','end',500)
 order=[0,2,1,3,4,5,6,7,8,9,10,11]
 groups=[(0,'TIMBER'),(2,'EARTH'),(4,'DEPOSITION'),(8,'INTERFACE'),(10,'LONG-TERM RESPONSE')]
 def end(j):return 65+53*j+48*sum(j>=k for k,_ in groups[1:])
 for k,label in groups:txt(912,end(k)-33,label,16,'#8E949D','start',700)
 def ribbon(x,y,w,X,Y,W,c,edge=False):
  dx=(X-x)*.47
  d=f'M{x} {y} C{x+dx} {y} {X-dx} {Y} {X} {Y} v{W} C{X-dx} {Y+W} {x+dx} {y+w} {x} {y+w}Z'
  a.append(f'<path d="{d}" fill="{c}" opacity="{0.87 if c!="#C1C6CD" else 0.63}" stroke="{"white" if edge else "none"}" stroke-width="3"/>')
 for i in range(12):
  w=widths[i//2];y=starts[i//2]+(w+2)*(i%2);e=end(order.index(i));c=color(i//2)
  ribbon(342,y,w,888,e-w*.22,w*.44,c,i==2)
  txt(912,e+7,tests[i],22,'#202229' if active and i<6 else '#999EA6')
 name='phases-01-03' if active else 'phases-grey'
 (out/(name+'.svg')).write_text(''.join(a)+'</svg>')
