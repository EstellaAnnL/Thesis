const sharp=require('sharp'),fs=require('fs')
let s='<svg xmlns="http://www.w3.org/2000/svg" width="1170" height="870" viewBox="0 0 1170 870">',t=''
const blue='#2A00FF',brown='#4C191B',grid='#DEDEE5',pt=(i,r)=>[585+r*Math.sin(i*Math.PI/4),425-r*Math.cos(i*Math.PI/4)]
function poly(r,c,w){s+='<polygon points="'+r.map((v,i)=>pt(i,v).join(',')).join(' ')+'" fill="none" stroke="'+c+'" stroke-width="'+w+'" stroke-linejoin="round"/>'}
function txt(x,y,l,z=17,a='middle',c='#242428'){t+='<text x="'+x+'" y="'+y+'" font-family="Arial, sans-serif" font-size="'+z+'" text-anchor="'+a+'" fill="'+c+'">'+l+'</text>'}
function mark(x,y,c){return '<'+(c===blue?'circle cx="'+x+'" cy="'+y+'" r="8.5"':'rect x="'+(x-8.5)+'" y="'+(y-8.5)+'" width="17" height="17"')+' fill="white" stroke="'+c+'" stroke-width="2.4"/>'}
for(let r of [70,150,230,310])poly(Array(8).fill(r),grid,1)
;['Tensile capacity','Lightweight spanning','Shape actuation','Compressive function','Acoustic mass','Thermal mass','Moisture buffering','Geometric adaptability'].forEach((l,i)=>{let [x,y]=pt(i,310);s+='<path d="M585 425L'+x+' '+y+'" stroke="'+grid+'" fill="none"/>';[x,y]=pt(i,390);txt(x+95*Math.sin(i*Math.PI/4)**5,y+6,l)})
const series=[[blue,[310,310,310,150,70,70,230,150]],[brown,[70,70,150,310,310,310,310,310]]]
for(let [c,r] of series)poly(r,c,5)
for(let [c,r] of series)r.forEach((v,i)=>s+=mark(...pt(i,v),c))
for(let [i,[c]] of series.entries()){let y=766+33*i;t+='<path d="M47 '+y+'h62" stroke="'+c+'" stroke-width="5"/>'+mark(78,y,c);txt(124,y+6,i?'Raw earth':'Timber',17,'start')}
txt(1127,768,'Qualitative role · inner to outer',15,'end','#565660')
txt(1127,798,'Limited · Conditional · Supporting · Primary',16,'end')
;(async()=>{for(let [name,labels] of [['timber-earth',t],['timber-earth-no-text','']]){let svg=s+labels+'</svg>';fs.writeFileSync(name+'.svg',svg);await sharp(Buffer.from(svg),{density:432}).png().toFile(name+'.png');if(labels)await sharp(Buffer.from(svg)).flatten({background:'white'}).resize(800).png().toFile('/tmp/webcompare.png')}})()
