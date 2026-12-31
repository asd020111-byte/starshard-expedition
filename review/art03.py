"""Rebuild offline ART review from the verified upstream 1.8.7 package."""
import base64, gzip, hashlib, re, subprocess
from pathlib import Path

src=gzip.decompress(base64.b85decode(Path("part-1.8.7-pt-00.txt").read_bytes())).decode()
expected='c0644011be2c5b48b748cb30992fa0a3f444040d51529d2d96e4ebb5cf966e83'
assert hashlib.sha256(src.encode()).hexdigest()==expected, 'v1.8.7 identity mismatch'
changes=[]
def patch(label,old,new):
    global src
    n=src.count(old)
    assert n==1,(label,n)
    src=src.replace(old,new,1)
    changes.append(label)
# The review switch is presentation-only and reads no persistent storage.
patch('review-switch + original impact texture helpers',
'const Ev=s=>s.stageId==="christmas-star-night"',
'''const ART01=new URLSearchParams(location.search).get("art")!=="0";
const ART01_COLORS={blade:["#ffcf73","#e85d3c"],arcane:["#d6f4ff","#8365ef"],arrow:["#d6fff0","#37c8bc"],earth:["#fff0bd","#e37836"],shield:["#e8fffe","#57b8ee"]};
function art01Family(id){
 const c=sA(id)||"";if(/guard|shield|heal|sanct|protect|ward|barrier/.test(id))return "shield";
 if(c==="greatsword"||/quake|rupture|smash|breaker/.test(id))return "earth";
 if(c==="longbow"||c==="crossbow1"||/arrow|bolt-shot|ranger|pierce|trap/.test(id))return "arrow";
 if(c==="wand1"||c==="longstaff"||/prism|magic|arcane|nova|chain|star-lance|comet/.test(id))return "arcane";
 return "blade"
}
function art01MakeTextures(scene){
 if(!ART01)return;
 for(const [key,colors] of Object.entries(ART01_COLORS)){
  const tex="art01-glint-"+key;if(scene.textures.exists(tex))continue;
  const canvas=document.createElement("canvas");canvas.width=128;canvas.height=128;
  const ctx=canvas.getContext("2d");if(!ctx)continue;
  const grad=ctx.createRadialGradient(64,64,0,64,64,60);
  grad.addColorStop(0,"#fff");grad.addColorStop(.09,colors[0]);grad.addColorStop(.22,colors[1]+"b8");grad.addColorStop(.48,colors[1]+"48");grad.addColorStop(1,colors[1]+"00");
  ctx.fillStyle=grad;ctx.fillRect(0,0,128,128);
  ctx.globalCompositeOperation="lighter";
  for(const [a,length,width,opacity] of [[0,59,5,.96],[Math.PI/2,48,3,.86],[Math.PI/4,34,2,.58],[-Math.PI/4,33,2,.52]]){
   ctx.save();ctx.translate(64,64);ctx.rotate(a);
   const g=ctx.createLinearGradient(-length,0,length,0);g.addColorStop(0,colors[0]+"00");g.addColorStop(.40,colors[0]+"80");g.addColorStop(.5,"#ffffff");g.addColorStop(.60,colors[0]+"80");g.addColorStop(1,colors[0]+"00");
   ctx.globalAlpha=opacity;ctx.fillStyle=g;ctx.beginPath();ctx.moveTo(-length,0);ctx.quadraticCurveTo(-8,-width,0,-width*1.1);ctx.quadraticCurveTo(8,-width,length,0);ctx.quadraticCurveTo(8,width,0,width*1.1);ctx.quadraticCurveTo(-8,width,-length,0);ctx.fill();ctx.restore();
  }
  scene.textures.addCanvas(tex,canvas);scene.textures.get(tex).setFilter(va.Textures.FilterMode.LINEAR);
 }
}
const Ev=s=>s.stageId==="christmas-star-night"''')
# Existing 8-dir frames: reduce temporal phase warp and feather previous frame with its own scale.
patch('eight-frame walking cadence','Math.sin(r*Math.PI*2)*(k>=8?.02:.045)','Math.sin(r*Math.PI*2)*(k>=8?(ART01?.008:.02):.045)')
patch('short eight-frame crossfade','FGt={walk:{duration:.04,cap:.25},attack:{duration:.03,cap:.22}}','FGt={walk:{duration:ART01?.052:.04,cap:ART01?.20:.25},attack:{duration:ART01?.044:.03,cap:ART01?.18:.22}}')
patch('preserve previous frame scale','setRotation(this.playerSprite.rotation).setScale(R,R).setOrigin(.5,this.playerBlendOriginY)','setRotation(this.playerSprite.rotation).setScale(ART01?this.playerBlendScale:R,ART01?this.playerBlendScale:R).setOrigin(.5,this.playerBlendOriginY)')
# Keep visual size separate from hitboxes; ordinary monsters easier to identify.
patch('ordinary mob readability','function HNt(s,e){return s==="small"&&e!=="treasure-goblin"?.5:1}','function HNt(s,e){return s==="small"&&e!=="treasure-goblin"?(ART01?.70:.5):1}')
# Avoid creating views for off-screen mobs (their simulation is unchanged).
patch('lazy off-screen mob rendering',
'let m=this.enemyViews.get(o.id);if(!m){if(m=this.makeEnemyView(o.def,o.x,o.y)',
'let m=this.enemyViews.get(o.id);if(ART01&&!m&&!this.onScreen(o.x,o.y,o.def.kind==="small"?190:340))continue;if(!m){if(m=this.makeEnemyView(o.def,o.x,o.y)')
old='this.registerUpright609(w,{x:0,y:-m.height-24}),'
patch('remove redundant rift label registrations',old*4,'(ART01?this.registerUpright609(w,{x:0,y:-m.height-24}):('+old*3+'this.registerUpright609(w,{x:0,y:-m.height-24}))),')
# New art textures are created once with the existing texture creation; no new per-frame canvas assets.
patch('generate original glint textures','makeFxTextures(){gzt(','makeFxTextures(){art01MakeTextures(this);gzt(')
patch('self cast flag in graphics fallback','follow:t.anchor==="self-follow"&&r,burstDone:!1,points:l}),z.skillFx581.active','follow:t.anchor==="self-follow"&&r,burstDone:!1,isSelf:r,points:l}),z.skillFx581.active')
patch('pooled visual peak cue','updateFx581(t){var h,g,r,k;','''art01Peak(id,x,y,angle,weight){
 if(!ART01||!this.onScreen(x,y,160)||this.transientActive.length>=this.budgets().transients-1)return;
 const tex="art01-glint-"+art01Family(id);if(!this.textures.exists(tex))return;
 const reduce=z.feedbackSettings.reduceFlash,heavy=Math.max(.55,Math.min(1.3,weight||.7)),scale=(z.degradeTier>=2?.60:.80)*heavy;
 this.spawnTransient(tex,x,y,16777215,scale*.38,scale*1.1,scale*.38,scale*1.1,reduce?.34:.82,.16,y+70,Number.isFinite(angle)?angle:0,0,!0);
}updateFx581(t){var h,g,r,k;''')
patch('graphics fallback peak hook','z.skillFx581.bursts+=1}if(f.t>=f.def.duration)','z.skillFx581.bursts+=1,f.isSelf&&this.art01Peak(f.def.skillId,n,c,f.angle,f.def.weight)}if(f.t>=f.def.duration)')
patch('sprite atlas peak hook','z.tsubuFx790.bursts+=1,f.isSelf){const u=this.applyFeedback','z.tsubuFx790.bursts+=1,f.isSelf){this.art01Peak(f.def.skillId,m,p,f.angle,f.def.weight);const u=this.applyFeedback')
# Maintain maximum opacity and original timing, but enhance the core and let fade remain readable.
patch('skill atlas peak scale and opacity','for(const o of f.sprs)o.setFrame(n),o.setAlpha(f.baseAlpha*c.bodyAlphaMul),o.setScale(d)','for(const o of f.sprs)o.setFrame(n),o.setAlpha(ART01?Math.min(.98,f.baseAlpha*c.bodyAlphaMul*(z.feedbackSettings.reduceFlash?1:1.12)):f.baseAlpha*c.bodyAlphaMul),o.setScale(ART01?d*(1+.045*Math.exp(-Math.pow((f.t-f.def.peakAt)/.12,2))):d)')
# Route new samples through the existing audio compressor, volume, spatial and voice-cap system.
cue_names=['slash-swing','armor-hit','arcane-bolt','bow-release','earth-smash','shield-pulse']
entries=','.join('"art01-'+n+'":"./art-review-sfx/'+n+'.ogg"' for n in cue_names)
patch('register 6 original samples','Uu={"weapon660-sword1":_N,','Uu={...(ART01?{'+entries+'}:{}),"weapon660-sword1":_N,')
patch('audio cue helper','swingWhoosh747(e){if(!this.gate("whoosh747",110,18))return;', '''art01Cue(cue,gain,spatial,gateMs=200){
 if(!ART01||this.sfxVolume<=0)return !1;const key="art01-"+cue;
 if(!this.kenney447.get(key)){if(!this.kenney447.has(key))this.playKenney447(key,gain,1,0,spatial);return !1;}
 if(!this.gate(key,gateMs,8))return !0;
 this.playKenney447(key,gain,.96+this.rand()*.08,0,spatial,!0,{offsetSec:0,maxDurSec:cue==="shield-pulse"?1.6:cue==="arcane-bolt"?1.15:.9});return !0;
}swingWhoosh747(e,weapon){const cue=({sword1:"slash-swing",greatsword:"slash-swing",longbow:"bow-release",crossbow1:"bow-release",wand1:"arcane-bolt",longstaff:"arcane-bolt"})[weapon];if(cue&&this.art01Cue(cue,.34,e,190))return;if(!this.gate("whoosh747",110,18))return;''')
patch('material-specific hit cue','hitThud747(e,t,i){if(!this.gate("thud747",e?60:85,18,e))return;','hitThud747(e,t,i){if((/metal|stone|armor|shell|crystal/.test(i?.material??""))&&this.art01Cue("armor-hit",e?.42:.30,i,e?155:210))return;if(!this.gate("thud747",e?60:85,18,e))return;')
patch('cast onset cue dispatch','try{if(this.skillAudio447Layer(e,r,h,g),o5(e)&&!this.labOld665Now())','try{const artCue=e==="auto"?"":({blade:"slash-swing",arcane:"arcane-bolt",arrow:"bow-release",earth:"earth-smash",shield:"shield-pulse"})[art01Family(e)];if((!artCue||!this.art01Cue(artCue,Math.min(.43,.30*r),h,artCue==="shield-pulse"?480:230))&&this.skillAudio447Layer(e,r,h,g),o5(e)&&!this.labOld665Now())')
patch('solo auto weapon-specific dispatch','he.swingWhoosh747(a),z.hitFeel746State.whooshes747+=1','he.swingWhoosh747(a,MF(WI("auto"))?.cls),z.hitFeel746State.whooshes747+=1')
# Add an unmistakable title marker, without touching account/cloud schema or game version.
patch('review title marker','<title>碎星遠征隊 Starshard Expedition</title>','<title>碎星遠征隊 Starshard Expedition · ART-02 審核版</title>')
# ART02: normalized action names for weapon-specific poses and 16-frame cast sequences.
patch('normalize weapon-specific attack and cast transitions',
 'function p0(s,e,t){return t?',
 'function art02Action(s){return s==="cast571"?"cast":/^(?:[gwsxb]attack)$/.test(s)?"attack":s}function p0(s,e,t){if(ART01){s=art02Action(s);e=art02Action(e)}return t?')
patch('avoid ghost trails on directional attack/cast turns',
 'this.playerDir!==this.playerPrevDir&&(h==="attack"||h==="cast"||this.playerPrevFrame==="attack"||this.playerPrevFrame==="cast")',
 'this.playerDir!==this.playerPrevDir&&(ART01?[art02Action(h),art02Action(this.playerPrevFrame)].some(q=>q==="attack"||q==="cast"):h==="attack"||h==="cast"||this.playerPrevFrame==="attack"||this.playerPrevFrame==="cast")')
patch('native weapon action gets short high-frame crossfade',
 'h==="walk"||h==="attack"?this.frameCountFor(z.playerAppearance,z.playerJob,this.playerDir,h):4)',
 'ART01&&art02Action(h)==="attack"&&h!=="attack"?16:h==="walk"||h==="attack"?this.frameCountFor(z.playerAppearance,z.playerJob,this.playerDir,h):4)')
# Combat animations are one-shot. The native quantizer wrapped phase=1 to 0.
# Clamp only non-looping actions and leave walk/idle cycle unchanged.
patch('hold terminal frame instead of replaying attack anticipation',
 'function Z1(s,e,t,i,h=0){const g=(h%1+1)%1;',
 'function Z1(s,e,t,i,h=0){const g=ART01&&(i==="attack"||i==="cast571"||/^[gwsxb]attack$/.test(i))?Math.max(0,Math.min(.999999,Number.isFinite(h)?h:0)):(h%1+1)%1;')
patch('clamp one-shot fallback animation phase',
 'r=i%g/g,k=t==="cast"?0:this.frameCountFor',
 'r=ART01&&t!=="walk"?Math.max(0,Math.min(.999999,i/g)):i%g/g,k=t==="cast"?0:this.frameCountFor')
# Locomotion uses the existing distance-derived gait phase; suppress added wobble
# for ready sprites because they already contain genuine foot and torso motion.
patch('reduce redundant painted sprite bob and lateral sway',
 'l=g.y*r*k+Math.abs(a)*1.1,f=g.x*r*k+a*1.7',
 'l=g.y*r*k+Math.abs(a)*(ART01?.55:1.1),f=g.x*r*k+a*(ART01?.8:1.7)')
# Prevent phase jumps on large correction or relocation, without modifying simulation.
patch('ignore teleport distance in local gait',
 'Math.hypot(d.x-this.renderPlayerPos.x,d.y-this.renderPlayerPos.y))),this.renderPlayerPos=d',
 'ART01&&Math.hypot(d.x-this.renderPlayerPos.x,d.y-this.renderPlayerPos.y)>120?0:Math.hypot(d.x-this.renderPlayerPos.x,d.y-this.renderPlayerPos.y))),this.renderPlayerPos=d')
# Reduce VFX overdraw at higher degrade tiers; keep latest woven particles.
patch('limit extra peak glints on constrained rendering tier',
 'if(!ART01||!this.onScreen(x,y,160)||this.transientActive.length>=this.budgets().transients-1)return;',
 'if(!ART01||z.degradeTier>=3||!this.onScreen(x,y,160)||this.transientActive.length>=Math.min(this.budgets().transients-1,z.degradeTier>=2?12:28))return;')
# Do not amplify the full-screen atlas in the reduce-flash setting.
# New source v1.8.7's default particles/weave/hitstop remain untouched.

assert len(changes)==27
loader=subprocess.check_output(["git","show","2e033b810773d5f8e4135599e5615f3c32e5eb39:index.html"]).decode()
loader=loader.replace('<head>',"""<head><meta http-equiv="Content-Security-Policy" content="connect-src 'self' data: blob:; form-action 'none'; frame-src 'none'; base-uri 'self'">""")
loader=loader[:loader.index("for(const k of await caches.keys())")]+loader[loader.index("}catch",loader.index("for(const k of await caches.keys())")):]
loader=loader.replace('1.8.7-pt','1.8.7-pt-art03b').replace('</title>',' · ART-03 審核版</title>')
s=src
s=s[:s.index('const SFt=')]+'''const SFt="",UFt="starshard-cloud-api-override-v1";function Rx(){return ""}'''+s[s.index('const Lx=(s=null)=>Rx'):]
s=s.replace('<head>','<head>'+re.search('<meta http-equiv=.*?>',loader)[0])
def patch(before, after):
    global s
    assert s.count(before) == 1, before
    s = s.replace(before, after)

# On checkpoint resume the simulation can exist before the scene creates its player container.
patch("const a=z.sim;if(!a)return;let l=k;", "const a=z.sim;if(!a||!this.playerView)return;let l=k;")
patch('FGt={walk:', 'FGt={...(ART01?{cast:{duration:.056,cap:.21},direction:{duration:.046,cap:.16}}:{}),walk:')
patch('ART01&&art02Action(h)==="attack"&&h!=="attack"?16','ART01&&h!=="attack"&&["attack","cast"].includes(art02Action(h))?16')
patch('s.cap*Math.pow(1-t,1.6)', 's.cap*(ART01?(1-t)*(1-t)*(1+2*t):Math.pow(1-t,1.6))')
# Ease the recovery without moving the strike or changing simulation timing.
patch('f+Math.floor((g-a)/(l-a)*n)', 'f+Math.floor(n*(ART01&&l===1?1-Math.pow((1-g)/(1-a),i==="xattack"?1.15:i==="battack"?1.25:i==="sattack"?1.35:1.18):(g-a)/(l-a)))')
patch('11+(g-.68)/.32*5','11+(ART01?1-Math.pow((1-g)/.32,1.22):(g-.68)/.32)*5')
patch('case"damage":break;case"kill":{', '''case"damage":{
 if(ART01 && U.crit && this.bobTime >= (this.nextArtCrit??0) && this.onScreen(U.x,U.y,80)){
   this.nextArtCrit=this.bobTime+(z.degradeTier>=2?.22:.09);
   this.art01Peak(U.source||"blade",U.x,U.y,-.55,.65)
 }
 break
}
case"kill":{
 if(ART01 && U.kind==="small" && !this.onScreen(U.x,U.y,200))break;
 if(ART01 && U.kind!=="small")this.art01Peak("quake",U.x,U.y-24,.4,1.15);
''')
for event, skill in [('bossBreak','quake'),('bossRecovery','shield')]:
    anchor='case"'+event+'":{this.staggerMarks.push'
    patch(anchor,'case"'+event+'":{this.art01Peak("'+skill+'",U.x,U.y-60,0,1.3);this.staggerMarks.push')
patch('scale*.38,scale*1.1,scale*.38,scale*1.1,reduce?.34:.82,.16', '''scale*.38,scale*(tex.endsWith("arrow")?1.55:1.1),scale*.38,scale*(tex.endsWith("blade")?.65:1.1),reduce?.34:.82,tex.endsWith("shield")?.26:.16''')
patch('art01Cue(cue,gain,spatial,gateMs=200){','art01Cue(cue,gain,spatial,gateMs=200,pitch=1){')
patch('this.playKenney447(key,gain,.96+this.rand()*.08','this.playKenney447(key,gain,pitch*(.96+this.rand()*.08)')
patch('h,artCue==="shield-pulse"?480:230)', '''h,artCue==="shield-pulse"?480:230,({
 "star-lance":1.18,"comet-rain":.86,"orbit-shards":1.12,"nova-ring":.94,
 "shard-blade":1.06,"falling-star":.81,"star-mend":1.15,"tailwind":1.21
})[e]??1)''')
patch('if(/guard|shield|heal','if(/star-mend|tailwind|guard|shield|heal')
patch('if(c==="greatsword"||/quake','if(c==="greatsword"||/falling-star|quake')
s=s.replace('ART-02 審核版','ART-03 審核版')
data=s.encode()
packed=base64.b85encode(gzip.compress(data,mtime=0))

loader=re.sub(r'sizes=\[.*?\],SHA=".*?"',f'sizes=[{len(packed)}],SHA="{hashlib.sha256(data).hexdigest()}"',loader)
Path('part-1.8.7-pt-art03b-00.txt').write_bytes(packed)
Path('index.html').write_text(loader)
