import sys, asyncio
from playwright.async_api import async_playwright

async def main(html, outdir, n):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1200, "height": 1500})
        await pg.goto("file://" + html)
        await pg.wait_for_timeout(500)
        for i in range(1, n + 1):
            await pg.locator(f"#s{i}").screenshot(path=f"{outdir}/slide_{i:02d}.png")
        await b.close()

asyncio.run(main(sys.argv[1], sys.argv[2], int(sys.argv[3])))
