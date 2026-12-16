const sharp=require('sharp'),fs=require('fs')
const colors=['#864C4F','#1E222B','#2A00FF','#FF0099','#FF95CC'],ink=colors[1],blue=colors[2],brown='#4C191B',pink=colors[3],grey='#515969'
const icons={
layers:'M-40 -17L0 -35 40 -17 0 1Z M-40 0L0 18 40 0 M-40 17L0 35 40 17',
controls:'M-39 23h78M-39 10h78M-39 -8h32v-14h-32ZM7 -8h32v-14h-32Z',
drop:'M0 -39Q-26 -6 -26 9A26 26 0 1 0 26 9Q26 -6 0 -39ZM-13 9q0 11 11 13',
curve:'M-41 -22H41 M-41 -8Q0 22 41 -8M-41 6Q0 61 41 6',
tag:'M-36 -32H3L38 3 3 38 -36 -1ZM-21 -16a5 5 0 1 0 10 0a5 5 0 1 0 -10 0',
table:'M-36 -30h72v60h-72ZM-36 -10h72M-36 10h72M-12 -30v60M12 -30v60',
time:'M0 -35a35 35 0 1 0 .1 0M0 -21V0l18 11',
graph:'M-23 -23L23 23M23 -23L-23 23'+[-28,28].flatMap(x=>[-28,28].map(y=>'M'+(x-7)+' '+y+'a7 7 0 1 0 14 0a7 7 0 1 0 -14 0')).join(''),
target:'M-40 -9Q0 47 40 -9M0 -38v39m-9 -10 9 10 9 -10',
fit:'M-36 -34v67h75M-27 21C9 20 -4 -24 34 -24M-23 9h1M-3 5h1M14 -10h1M28 -34h1',
search:'M-32 -9a24 24 0 1 0 48 0a24 24 0 1 0 -48 0M10 9l26 26M-18 -9h20M-9 -17l-9 8 9 8',
nozzle:'M-21 -36v17l15 15h12l15 -15v-17ZM0 6v3M-34 20h38M-39 33h78',
compare:'M-40 -23Q0 9 40 -23M-40 -11Q0 61 40 -11M0 4v11',
adjust:'M-36 -23h22m14 0h36M-36 0h43m14 0h15M-36 23h15m14 0h43M-14 -30h14v14h-14ZM7 -7h14v14H7ZM-21 16h14v14h-14Z',
spread:'M-31 -18v43m-7 -43h14m-14 43h14M0 -32v44m-7 -44h14m-14 44h14M31 -9v42m-7 -42h14m-14 42h14',
cycle:'M-33 -5A34 34 0 0 1 31 -14l-16 -4M31 -14l3 -16M33 5A34 34 0 0 1 -31 14l16 4M-31 14l-3 16M-12 0l9 9 16 -18'}
const data=[
['Data Collection','controls',[
['Controlled experiments','Isolate a material effect','under repeatable conditions.','','controls'],
['Geometric surveys','Capture the spatial form','of an assembly.','','curve'],
['Case studies','Document how practitioners','make fabrication decisions.','','tag'],
['Sensor monitoring','Observe how material states','change during fabrication.','','time']]],
['Data Management','graph',[
['Relational modelling','Organise comparable trials','in tables linked by identifiers.','','table'],
['BIM integration','Connect geometry and data','to building components.','','layers'],
['Material ontology','Define shared concepts','and their relationships.','','graph'],
['Time-series databases','Organise observations by','sensor, specimen and time.','','time']]],
['Computational Processing','fit',[
['Statistical modelling','Estimate relationships','from experimental data.','','fit'],
['Inverse design','Search a simulation for','inputs that fit a target.','','curve'],
['Rule-based reasoning','Apply explicit conditions','to infer a suitable action.','','graph'],
['Machine learning','Learn to predict outcomes','from recorded examples.','','search']]],
['Adaptive Fabrication','cycle',[
['Iterative prototyping','Revise the next prototype','using the previous result.','','cycle'],
['Model-based adaptation','Update fabrication plans','using simulated behaviour.','','curve'],
['Human-in-the-loop control','Let an operator interpret','and authorise changes.','','adjust'],
['Closed-loop control','Use measurements to alter','the ongoing process.','','target']]],
['Validation','target',[
['Replication studies','Check whether the effect','recurs in independent tests.','','spread'],
['Predictive validation','Compare predictions with','independent observations.','','compare'],
['Expert evaluation','Assess whether decisions','fit fabrication practice.','','search'],
['Comparative trials','Compare adaptive control','with a fixed baseline.','','controls']]]]
async function run(){
let tiles=[]
for(let [i,[name,icon,rows]] of data.entries()){
let c=colors[i],s='<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="760" viewBox="0 0 1800 760">'
function text(x,y,t,z,w=400,f=ink){s+='<text x="'+x+'" y="'+y+'" font-family="Helvetica Neue,Arial,sans-serif" font-size="'+z+'" font-weight="'+w+'" fill="'+f+'" text-anchor="middle">'+t+'</text>'}
function node(x,y,k,r){
s+='<g transform="translate('+x+' '+y+') scale('+r/85+')"><circle r="85" fill="none" stroke="'+c+'" stroke-width="4"/><circle r="69" fill="'+c+'"/><path d="'+icons[k]+'" fill="none" stroke="'+(i==4?ink:'white')+'" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>'}
text(900,65,name,48,700)
node(900,181,icon,82)
rows.forEach(([t,a,b,d,k],j)=>{
let x=240+j*440
s+='<path d="M900 268 C900 344 '+x+' 292 '+x+' 393" stroke="'+c+'" stroke-width="4" fill="none"/>'
node(x,467,k,69)
text(x,595,t,30,700)
;[a,b,d].forEach((v,l)=>text(x,655+l*36,v,25,400,grey))
})
s+='</svg>'
let file=(46+i)+'-'+name.toLowerCase().replaceAll(' ','-')
fs.writeFileSync(file+'.svg',s)
await sharp(Buffer.from(s),{density:288}).png().toFile(file+'.png')
tiles.push({input:await sharp(file+'.png').resize(900).png().toBuffer(),left:0,top:i*410})
}
await map(tiles);await sharp({create:{width:900,height:2450,channels:3,background:'white'}}).composite(tiles).png().toFile('overview.png')}
run()
async function map(tiles){
let s='<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="800" viewBox="0 0 1800 800">'
function label(x,y,t,z,w=400,c=ink){s+='<text x="'+x+'" y="'+y+'" font-family="Helvetica Neue,Arial,sans-serif" text-anchor="middle" font-size="'+z+'" font-weight="'+w+'" fill="'+c+'">'+t+'</text>'}
label(900,58,'Four possible research workflows',42,700)
const rows=['Explain a material effect','Design for a target shape','Transfer expert knowledge','Respond during fabrication']
data.forEach(([n,k,a],i)=>{
let x=380+313*i
label(x,124,n,24,700)
a.forEach(([t],j)=>{
let y=223+j*147
if(!i){label(115,y+8,'0'+(j+1),28,700);label(1005,y-34,rows[j],25,600,grey)}
if(i<4)s+='<path d="M'+(x+20)+' '+y+'h270l-10 -6m10 6 -10 6" fill="none" stroke="#A3AAB5" stroke-width="2"/>'
s+='<circle cx="'+x+'" cy="'+y+'" r="13" fill="'+colors[i]+'"/>'
label(x,y+47,t,22,500)
})})
label(900,779,'Read each row from left to right. Methods can be combined across rows.',23,400,grey)
s+='</svg>';fs.writeFileSync('workflows.svg',s);await sharp(Buffer.from(s),{density:288}).png().toFile('workflows.png');tiles.push({input:await sharp('workflows.png').resize(900).png().toBuffer(),top:2050,left:0})}
