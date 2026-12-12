# 방문자 흐름 찍기: 대문 → 타일 누름 → 우연 결과 → 내 사진으로 → 보관 → 작업
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,service_workers='allow')
        pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:print('CON',m.text) if m.type=='error' and 'Failed to load' not in m.text else None)
        await pg.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith(('data:','blob:')) else r.abort())
        await pg.goto('http://localhost:8765/');await pg.wait_for_timeout(2500)
        await pg.click('.gcols .gt');await pg.wait_for_function("window.__tuna.U&&!document.getElementById('ushare').hidden",timeout=40000)
        print('타일→',await pg.evaluate("[__tuna.U.tone,__tuna.U.form,location.hash].join(' ')"))
        await pg.screenshot(path='n_play1.png',full_page=True)
        await pg.set_input_files('#umine',sys.argv[1]);await pg.wait_for_function("window.__tuna.U&&__tuna.U.mine&&!document.getElementById('ushare').hidden",timeout=40000)
        print('내 사진→',await pg.evaluate("[__tuna.U.tone,__tuna.U.form].join(' ')"))
        await pg.fill('#uline','눈 온 아침, 아무도 안 밟은 길');await pg.dispatch_event('#uline','change');await pg.wait_for_timeout(600)
        await pg.screenshot(path='n_play2.png',full_page=True)
        await pg.click('#nav [data-v=works]');await pg.wait_for_timeout(2500);await pg.screenshot(path='n_works.png',full_page=False)
        await pg.click('#nav [data-v=desk]');await pg.wait_for_timeout(1200);await pg.screenshot(path='n_desk.png',full_page=True)
        await b.close()
asyncio.run(main())
