# 대문 시험: 맨 위 종이를 문지르고 → 단추가 나오는지 → 우연에서 형식 고르기
import asyncio,math
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,service_workers='allow')
        pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',e))
        await pg.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith(('data:','blob:')) else r.abort())
        await pg.goto('http://localhost:8765/');await pg.wait_for_function("window.__tuna&&__tuna.U&&__tuna.U.rubM",timeout=30000);await pg.wait_for_timeout(600)
        await pg.screenshot(path='gt0.png')
        bx=await pg.locator('#gcv').bounding_box();X=lambda u:bx['x']+bx['width']*u;Y=lambda v:bx['y']+bx['height']*v
        await pg.mouse.move(X(.1),Y(.1));await pg.mouse.down()
        for i in range(120): await pg.mouse.move(X(.1+.8*(.5+.5*math.sin(i*.9))),Y(.1+.8*i/120))
        await pg.mouse.up();await pg.wait_for_timeout(500);await pg.screenshot(path='gt1.png')
        print('단추',await pg.evaluate("!document.getElementById('gacts').hidden"),'blob',await pg.evaluate("__tuna.U.blob&&__tuna.U.blob.size"))
        await pg.click('#nav [data-v=play]');await pg.wait_for_timeout(600);await pg.click('#dice [data-a=form]');await pg.wait_for_timeout(300);await pg.screenshot(path='gt2.png')
        await pg.click('#uforms [data-f=\"청사진\"]');await pg.wait_for_function("__tuna.U.form==='청사진'&&!document.getElementById('ushare').hidden",timeout=30000)
        print('고른 형식',await pg.evaluate("__tuna.U.form"));await b.close()
asyncio.run(main())
