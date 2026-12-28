const {open}=require('./lib');(async()=>{const g=await open('out/all.html',{w:640,h:400});await g.ev(()=>{window.sec=t=>{for(let i=0;i<t;i+=.033){D.safe=9;tick(.033)}}});
await g.ev(()=>{enterWorld('trimotor',{x:-1000,z:500,yaw:0});P.pos.y=260;D.landed=false;P.speed=60;P.vel.set(0,0,-60);sec(.3);OW.exitVeh();sec(4)});await g.shot('out/p_chute.png');
await g.ev(()=>{enterWorld('foot',{x:-20,z:-1500,yaw:2.6});sec(8);look3.e=.1;sec(1)});await g.shot('out/p_top.png');
await g.ev(()=>{hour=TOD.Night;S.tod='Night';updateSky(0,true);OW.teleport(50,430,0);sec(12)});await g.shot('out/p_night.png');console.log(g.err);await g.close()})()
