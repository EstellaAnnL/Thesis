const sharp=require('sharp'),fs=require('fs')
const colors=['#864C4F','#1E222B','#2A00FF','#FF0099','#FF95CC'],ink=colors[1],blue=colors[2],brown='#4C191B',pink=colors[3],grey='#515969'
const data=[
['Data Collection','How does wet earth change timber curvature?',[
['Prepare specimens','Match strips by board,','grain and initial moisture.','layers'],
['Run control tests','Compare bare, water-only,','film-only, isolated and','direct-contact specimens.','controls'],
['Track moisture','Measure timber moisture','separately from assembly','mass. Log local humidity.','drop'],
['Trace curvature','Photograph each profile','at set intervals and fit','an arc to each trace.','curve']],
'Pair moisture and curvature readings by specimen and time.'],
['Data Management','How can each curve be traced back to its specimen?',[
['Assign identifiers','Link each specimen to its','timber board, earth batch','and control group.','tag'],
['Define the variables','Record layer thickness,','moisture, deposition','position and pattern.','table'],
['Align observations','Match each image and','sensor reading to elapsed','time since deposition.','time'],
['Link the records','Connect materials, tests','and measured responses','in a material ontology.','graph']],
'Retrieve a curvature trace together with its preparation and test conditions.'],
['Computational Processing','Which material settings could produce a target curve?',[
['Define the target','Set the desired curvature,','observation time and','acceptable deviation.','target'],
['Fit a response model','Use measured trials to fit','curvature as a function of','settings and time.','fit'],
['Solve in reverse','Search tested ranges for','settings that minimise','predicted curvature error.','search'],
['Select a trial','Choose feasible thickness,','moisture and deposition','settings for a prototype.','table']],
'Send the candidate settings and predicted curve to fabrication.'],
['Adaptive Fabrication','How does the measured shape guide the next trial?',[
['Prepare the layers','Set timber thickness and','initial moisture. Mix earth','to the chosen water ratio.','layers'],
['Deposit earth','Apply the chosen pattern','on the surface or in a','pocket. Log wet mass.','nozzle'],
['Measure the response','Track the bending profile','and compare it with the','target at the same time.','compare'],
['Adjust the next trial','If error exceeds tolerance,','change one setting and','repeat with a fresh strip.','adjust']],
'Repeat with revised settings until the profile falls within tolerance.',true],
['Validation','Does the target shape hold across specimens and humidity cycles?',[
['Test fresh specimens','Repeat the selected setup','on independent strips','with matched controls.','controls'],
['Quantify error','Compare measured and','target curvature at the','specified time.','compare'],
['Check repeatability','Report the mean error','and spread across','independent specimens.','spread'],
['Cycle humidity','Measure residual drift','and inspect for cracking','or separation of layers.','cycle']],
'Report shape accuracy, repeatability and damage alongside the test conditions.']]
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
async function run(){
let tiles=[]
for(let [i,[name,q,rows,out,loop]] of data.entries()){
let c=colors[i],s='<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="800" viewBox="0 0 1800 800">'
function text(x,y,t,z,w=400,f=ink,a='middle'){s+='<text x="'+x+'" y="'+y+'" font-family="Helvetica Neue,Arial,sans-serif" font-size="'+z+'" font-weight="'+w+'" fill="'+f+'" text-anchor="'+a+'">'+t+'</text>'}
function path(d,f,h=3){s+='<path d="'+d+'" stroke="'+f+'" stroke-width="'+h+'" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'}
function dot(x,y,r,f){s+='<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+f+'"/>'}
path('M44 55H1756','#DBDEE4',2)
data.forEach(([n],j)=>{let x=[52,373,725,1140,1540][j];dot(x,55,j==i?12:7,j==i?c:'#C9CED6');text(x+23,37,n,23,j==i?700:400,j==i?ink:'#757C86','start')})
text(900,156,q,44,700)
rows.forEach(([t,...rest],j)=>{
let x=235+443*j,y=330,k=rest.pop()
if(j<3)path('M'+(x+99)+' 330h242m-15 -9 15 9 -15 9',c,4)
s+='<circle cx="'+x+'" cy="330" r="85" stroke="'+c+'" stroke-width="4" fill="none"/>'
dot(x,y,69,c)
s+='<g transform="translate('+x+' 330)">';path(icons[k],i==4?ink:'white',5);s+='</g>'
text(x,478,t,32,700);rest.forEach((v,b)=>text(x,528+b*36,v,27,400,grey))
})
if(loop)path('M1564 623Q1564 665 1518 665H281Q235 665 235 623m-9 14 9 -14 9 14',c,3)
else path('M60 675H1740','#DEE1E7',2)
text(900,744,out,31,600)
s+='</svg>'
let file=(46+i)+'-'+name.toLowerCase().replaceAll(' ','-')
fs.writeFileSync(file+'.svg',s)
await sharp(Buffer.from(s),{density:288}).png().toFile(file+'.png')
tiles.push({input:await sharp(file+'.png').resize(900).png().toBuffer(),left:0,top:i*420})
}
await sharp({create:{width:900,height:2080,channels:3,background:'white'}}).composite(tiles).png().toFile('overview.png')}
run()
