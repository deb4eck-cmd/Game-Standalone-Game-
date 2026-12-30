// menu and the Fly mode maps: node mn.js file prefix maps...
const {open}=require('./lib');(async()=>{const g=await open(process.argv[2],{w:960,h:540,q:'high',save:{total:90000}});const k=process.argv[3];
if(process.argv[4]=="menu"){await g.p.waitForTimeout(300);await g.ev(()=>{for(let i=0;i<6;i++)tick(.03)});await g.shot('out/'+k+'_menu.png')}else for(const m of process.argv.slice(4)){await g.ev(m=>{S.env=+m;setWorld(S.env);S.mode='classic';start()},m).catch(e=>console.log(e.message.slice(0,300)));await g.ev(()=>{for(let i=0;i<26;i++)tick(.05)});await g.shot('out/'+k+'_'+m+'.png');}
console.log(g.err);await g.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,500));process.exit(1)})
