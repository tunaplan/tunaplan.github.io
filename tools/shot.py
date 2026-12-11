# 화면 찍기: python3 shot.py <주소> <저장.png> [폭=390] [높이=844] [full=1] [기다림ms=2500] [실행할 JS]
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    url,out=sys.argv[1],sys.argv[2];w=int(sys.argv[3]) if len(sys.argv)>3 else 390;h=int(sys.argv[4]) if len(sys.argv)>4 else 844
    full=(sys.argv[5]!='0') if len(sys.argv)>5 else True;wait=int(sys.argv[6]) if len(sys.argv)>6 else 2500;js=sys.argv[7] if len(sys.argv)>7 else ''
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if w<600 else 1,service_workers='allow')
        pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',e))
        await pg.route('**/*',lambda r:r.continue_() if ('localhost' in r.request.url or r.request.url.startswith(('data:','blob:'))) else r.abort())
        await pg.goto(url);await pg.wait_for_timeout(wait)
        if js:
            r=await pg.evaluate(js)
            if r is not None:print('JS',r)
            await pg.wait_for_timeout(wait)
        await pg.screenshot(path=out,full_page=full);await b.close()
asyncio.run(main())
