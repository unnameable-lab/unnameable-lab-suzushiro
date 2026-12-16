# 曲の頭から終わりまでを12秒おきに撮り、/tmp/sweep0.jpg と /tmp/sweep1.jpg に並べる。リポジトリの直下で実行する。
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':390,'height':760},device_scale_factor=1)
        errs=[];pg.on('pageerror',lambda e: errs.append(str(e)));pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
        await pg.goto('file://'+__import__('os').path.abspath('index.html'));await pg.wait_for_timeout(800)
        await pg.evaluate("document.getElementById('start').style.display='none';useAu=false;playing=true")
        ts=list(range(4,244,12))
        for i,t in enumerate(ts):
            await pg.evaluate(f"seek({t-1.2})");await pg.wait_for_timeout(1500)
            await pg.screenshot(path=f'/tmp/sw{i}.jpg',type='jpeg',quality=70)
        print('errors',errs[:5]);await b.close()
    for n,(a,z) in enumerate([(0,10),(10,20)]):
        m=Image.new('RGB',(195*10,380))
        for k,i in enumerate(range(a,z)): m.paste(Image.open(f'/tmp/sw{i}.jpg').resize((195,380)),(k*195,0))
        m.save(f'/tmp/sweep{n}.jpg',quality=82)
asyncio.run(main())
