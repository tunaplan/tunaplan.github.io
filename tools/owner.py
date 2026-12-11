import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':1100,'height':800},service_workers='allow')
        pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',e))
        await pg.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith(('data:','blob:')) else r.abort())
        await pg.goto('http://localhost:8765/#me=test');await pg.wait_for_timeout(1500);await pg.goto('http://localhost:8765/#desk');await pg.reload();await pg.wait_for_timeout(2000)
        await pg.set_input_files('#photo',sys.argv[1]);await pg.wait_for_timeout(9000)
        await pg.screenshot(path='o_desk.png',full_page=True)
        await pg.click('#nav [data-v=works]');await pg.wait_for_timeout(2500);await pg.evaluate("scrollTo(0,document.body.scrollHeight)");await pg.wait_for_timeout(800);await pg.screenshot(path='o_works.png')
        await pg.click('#nav [data-v=play]');await pg.wait_for_timeout(600);await pg.screenshot(path='o_play.png')
        await b.close()
asyncio.run(main())
