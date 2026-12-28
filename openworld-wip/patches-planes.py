# Vehicles > Aircraft in the main menu lists every Fly plane, not only the bought ones.
P=[
('return c=="Aircraft"?l.concat(S.owned.slice().sort((a,b)=>a-b).map(i=>"own"+i)):l};',
 'return c=="Aircraft"?PLANES.map((_,i)=>i).sort((a,b)=>!owns(a)-!owns(b)||PLANES[a].price-PLANES[b].price).map(i=>"own"+i).concat(l):l};'),
('want("Buy "+v.n,v.price,()=>{S.veh.own.push(v.id);','want("Buy "+v.n,v.price,()=>{if(v.id.startsWith("own"))S.owned.push(+v.id.slice(3));else S.veh.own.push(v.id);'),
('d:"From your hangar",','d:owns(i)?"From your hangar":"Plane from Fly mode",'),
]
