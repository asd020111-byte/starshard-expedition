"""Rebuild the first ART-03 pass from the isolated ART-02 commit."""
import base64, gzip, hashlib, re, subprocess
from pathlib import Path

def read_base(name):
    return subprocess.check_output(['git','show','35186c87791f1e2e927aa503df18943262c9191d:'+name])

s = gzip.decompress(base64.b85decode(read_base('part-art02-00.txt'))).decode()
def patch(before, after):
    global s
    assert s.count(before) == 1, before
    s = s.replace(before, after)

patch('PGt={walk:', 'PGt={...(ART01?{cast:{duration:.056,cap:.21},direction:{duration:.046,cap:.16}}:{}),walk:')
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
loader=read_base('index.html').decode().replace('pt-art02','pt-art03a').replace('ART-02 審核版','ART-03 審核版')
loader=re.sub(r'sizes=\[.*?\],SHA=".*?"',f'sizes=[{len(packed)}],SHA="{hashlib.sha256(data).hexdigest()}"',loader)
Path('part-art02-00.txt').write_bytes(packed)
Path('index.html').write_text(loader)
