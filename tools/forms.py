# 우연 형식 그려 보기: python3 forms.py <out폴더> 형식[:작업id] ...   (형식 '' = 아무거나)
import asyncio,sys,base64,os
from playwright.async_api import async_playwright
async def main():
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport={'width':430,'height':900},service_workers='allow')
        pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',e))
        await pg.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith(('data:','blob:')) else r.abort())
        await pg.goto('http://localhost:8765/#about');await pg.wait_for_timeout(2500)
        await pg.evaluate("document.fonts.ready")
        for a in sys.argv[2:]:
            form,_,wid=a.partition(':')
            r=await pg.evaluate("""async([f,w])=>{await __tuna.uThrow(f,w||undefined);const U=__tuna.U;if(!U)return null;const c=document.getElementById('ucv');return [U.tone,U.form,U.items[0].id,c.toDataURL('image/jpeg',.86)]}""",[form,wid])
            if not r: print('없음',a);continue
            open(f"{out}/{r[1].replace(' ','')}.jpg",'wb').write(base64.b64decode(r[3].split(',')[1]));print(r[:3])
        await b.close()
asyncio.run(main())
