# Online inside a claude.ai artifact: WebRTC is blocked there, so the page's "room" capability carries the poses.
# Everywhere else (GitHub page) PeerJS stays as it was.
ROOMFN='''/* ---- the same rooms inside a claude.ai page: everyone keeps their pose in their presence ---- */
const netCl=()=>!!(window.claude&&window.claude.use);
async function netRoom(host,me){let r=null;try{const all=await window.claude.use("room");if(me!=ROOMS.try_)return;if(all)r=await all.join("sr-"+ROOMS.code.toLowerCase())}catch(e){r=null}
 if(me!=ROOMS.try_){if(r)r.leave().catch(()=>{});return}
 if(!r)return netOff("Online is not available here. Everyone needs to be signed in and invited to this page.");
 ROOMS.room=r;ROOMS.peer={destroy:()=>{ROOMS.room=null;r.leave().catch(()=>{})}};ROOMS.my=netPick();ROOMS.joined=performance.now();ROOMS.hostSeen=0;ROOMS.meKey=undefined;clearInterval(ROOMS.timer);ROOMS.timer=setInterval(netRoomTick,66);netRoomTick()}
function netRoomTick(){const r=ROOMS.room;if(!r||ROOMS.st=="off")return;const now=performance.now(),host=ROOMS.host;r.presence({g:1,h:host?1:0,n:ROOMS.my,p:netPose()}).catch(()=>{});
 const all=r.peers(),mine=all.find(q=>q.sameTab),others=all.filter(q=>!q.sameTab&&q.presence&&q.presence.g===1&&Number.isInteger(q.presence.n)&&q.presence.n>=0&&q.presence.n<256),hq=others.find(q=>q.presence.h===1);
 if(!mine)return;if(host||hq)ROOMS.hostSeen=now;
 if(ROOMS.st=="wait"){if(!host&&!hq){if(now-ROOMS.joined>6000)netOff("No open room with this code.");return}if(!host&&others.length>=NET_MAX)return netOff("This room is full.")}
 else if(!host&&now-ROOMS.hostSeen>6000)return netOff("The room was closed.");
 const N={[mine.peer]:ROOMS.my};for(const q of others.slice(0,NET_MAX-1))N[q.peer]=q.presence.n;
 const old=ROOMS.names,keys=Object.keys(N),changed=keys.join()!=Object.keys(old).join();ROOMS.names=N;ROOMS.meKey=mine.peer;ROOMS.hostKey=host?mine.peer:hq?hq.peer:ROOMS.hostKey;
 for(const k in ROOMS.rem)if(N[k]===undefined)netDrop(k);
 if(ROOMS.st=="wait"){ROOMS.slot=host?0:others.length;clearTimeout(ROOMS.wait);ROOMS.st="on";ROOMS.msg="";netMenu()}
 else if(changed){for(const k in N)if(old[k]===undefined)netTell(netName(N[k])+" joined");for(const k in old)if(N[k]===undefined)netTell(netName(old[k])+" left");netMenu()}
 for(const q of others)if(N[q.peer]!==undefined){const p=netCheck(q.presence.p);if(p)netTake(q.peer,p)}}
function netPick()'''
P=[
('function netPick()',ROOMFN),
(' try{await netLib()}catch(e)',' if(netCl())return netRoom(host,me);\n try{await netLib()}catch(e)'),
('ROOMS.host=false;ROOMS.names={};','ROOMS.host=false;ROOMS.names={};ROOMS.meKey=ROOMS.hostKey=undefined;'),
('<span>${+s==ROOMS.slot?"you":+s==0?"opened the room":""}</span>','<span>${ROOMS.meKey!==undefined?s==ROOMS.meKey?"you":s==ROOMS.hostKey?"opened the room":"":+s==ROOMS.slot?"you":+s==0?"opened the room":""}</span>'),
('${btn("net:share","Send invite link")}','${netCl()?`<p class="hint">Friends open this page, choose Online, type the code and press Join room.</p>`:btn("net:share","Send invite link")}'),
('${ROOMS.want?btn("net:make","Create my own room"):""}${note}`','${ROOMS.want?btn("net:make","Create my own room"):""}${netCl()?`<p class="hint">Friends can join when this page is shared with them and they are signed in. There are no passwords, typed names or chat.</p>`:note}`'),
]
