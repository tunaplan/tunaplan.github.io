# 문지르기 시험: 처음 상태 → 마우스로 문지른 뒤 상태를 찍는다
import asyncio,base64,sys
from playwright.async_api import async_playwright
async def main():
    wid=sys.argv[1] if len(sys.argv)>1 else ''
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,service_workers='allow')
        pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',e))
        await pg.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith(('data:','blob:')) else r.abort())
        await pg.goto('http://localhost:8765/#about');await pg.wait_for_timeout(2500)
        await pg.evaluate("([w])=>__tuna.uThrow('문지르기',w||undefined)",[wid]);await pg.evaluate("location.hash='#play'");await pg.wait_for_timeout(800)
        save=lambda n:pg.evaluate("document.getElementById('ucv').toDataURL('image/jpeg',.88)")
        open('rub0.jpg','wb').write(base64.b64decode((await save(0)).split(',')[1]))
        bx=await pg.locator('#ucv').bounding_box();X=lambda u:bx['x']+bx['width']*u;Y=lambda v:bx['y']+bx['width']*v
        await pg.mouse.move(X(.1),Y(.15));await pg.mouse.down()
        import math
        for i in range(140):
            t=i/140;await pg.mouse.move(X(.12+.76*(.5+.5*math.sin(i*.9))),Y(.15+.7*t))
        await pg.mouse.up();await pg.wait_for_timeout(500)
        open('rub1.jpg','wb').write(base64.b64decode((await save(1)).split(',')[1]))
        print(await pg.evaluate("[__tuna.U.form,__tuna.U.items[0].id,__tuna.U.blob&&__tuna.U.blob.size].join(' ')"))
        await pg.screenshot(path='rub_screen.png');await b.close()
asyncio.run(main())
