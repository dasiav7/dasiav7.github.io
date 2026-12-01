# Print the rendered CV page (_site/cv-pdf.html) to an A4 PDF with headless Chrome
import asyncio, pathlib, sys
from playwright.async_api import async_playwright

SITE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "_site").resolve()

async def main():
    async with async_playwright() as p:
        try:
            browser = await p.chromium.launch(channel="chrome")  # system Chrome on the GitHub runner
        except Exception:
            browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto((SITE / "cv-pdf.html").as_uri(), wait_until="networkidle")
        await page.evaluate("document.fonts.ready")
        await page.pdf(path=str(SITE / "Jia-Ying-Su-CV.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
        await browser.close()

asyncio.run(main())
