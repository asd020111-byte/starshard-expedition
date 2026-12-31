"""Run against a fresh isolated review origin. Uses ephemeral Chromium storage."""
from playwright.sync_api import sync_playwright

origin = "http://127.0.0.1:8091/"
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader'])
    context = browser.new_context(viewport=dict(width=844,height=390),is_mobile=True,has_touch=True)
    context.route('**/*',lambda route:route.continue_() if route.request.url.startswith(origin) else route.abort())
    page = context.new_page()
    errors = []
    page.on("response",lambda response: errors.append(response.url) if response.status >= 400 else None)
    page.on('pageerror',lambda error:errors.append(error.stack))
    page.goto(origin)
    page.get_by_text("目前為本機帳號",exact=False).first.wait_for(timeout=60000)
    def submit(label):
        for field in page.locator("input:visible").all():
            if field.get_attribute('type') != 'checkbox':
                field.fill('localreview88')
        page.get_by_text(label,exact=True).first.tap()
    submit("註冊並登入")
    page.get_by_text('建立角色，進入營地',exact=True).wait_for()
    submit("建立角色，進入營地")
    page.get_by_text('跳過引導',exact=True).first.tap()
    session = context.new_cdp_session(page)
    def touch(kind,x=0,y=0):
        session.send('Input.dispatchTouchEvent',dict(type='touch'+kind,touchPoints=[] if kind=='End' else [dict(x=x,y=y)]))
    def move(dx,dy,direction):
        touch('Start',248,224)
        try:
            for k in range(1,5):
                touch('Move',248+dx*k,224+dy*k)
            page.wait_for_function("""dir=>{
              const key=__starshard.getState().playerFrameKey;
              return key.startsWith(dir+':walk:') && key.includes(':ready:')
            }""",arg=direction,timeout=8000)
            print(page.evaluate('__starshard.getState().playerFrameKey'),flush=True)
        finally:
            touch('End')
    for gender in 'mf':
        page.evaluate('g=>__starshard.debugSetGender588(g)',gender)
        page.wait_for_function("g=>__starshard.getState().playerFrameKey.includes(':ready:'+g+'|')",arg=gender,timeout=45000)
        for dx,dy,direction in [(16,0,'e'),(-16,0,'w'),(0,16,'s'),(0,-16,'n'),(11,11,'se'),(-11,-11,'nw'),(-11,11,'sw'),(11,-11,'ne')]:
            move(dx,dy,direction)
    page.set_viewport_size(dict(width=390,height=844))
    page.wait_for_timeout(900)
    move(11,11,'se')
    page.set_viewport_size(dict(width=844,height=390))
    for weapon in ['sword','greatsword','wand','longstaff','bow','longbow']:
        page.evaluate('__starshard.debugReturnTown()')
        page.wait_for_timeout(500)
        cls=page.evaluate("w=>__starshard.debugEquipWeapon588('gear-'+w).cls",weapon)
        page.evaluate("""()=>{
          __starshard.debugStartBattle("fallen-isle-1");
          const s=__starshard.debugSim();
          s.autoSkillChoice=s.autoChestChoice=s.autoNextWave=s.autoMove=true;
          s.player.hp=s.player.maxHp=50000;
          for(const id of s.skillPoolIds().slice(0,6)) s.skills.set(id,3);
          s.gmSpawn('normal',30)
        }""")
        page.wait_for_function("""cls=>{
          const s=__starshard.debugSim();
          return s.weaponClass541===cls && s.time>=5 && s.damageStats.total>0 && s.kills>0
        }""",arg=cls,timeout=45000)
        print(cls,page.evaluate("""()=>{
          const s=__starshard.debugSim();
          return [s.kills,s.damageStats.total,Array.from(s.damageStats.bySource.keys())]
        }"""),flush=True)
    assert not errors,errors
    browser.close()
