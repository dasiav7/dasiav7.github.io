# Print the rendered CV page (_site/cv-pdf.html) to an A4 PDF with headless Chrome
import asyncio, functools, http.server, pathlib, sys, threading
from playwright.async_api import async_playwright

SITE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "_site").resolve()

def serve(port=8765):
    # Serve the built site locally so root-relative fonts and styles load
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    handler = functools.partial(Quiet, directory=str(SITE))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{port}"

async def main():
    base = serve()
    async with async_playwright() as p:
        try:
            browser = await p.chromium.launch(channel="chrome")  # system Chrome on the GitHub runner
        except Exception:
            browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(base + "/cv-pdf.html", wait_until="networkidle")
        await page.evaluate("document.fonts.ready.then(() => true)")
        await page.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")  # print collapsed sections too
        await page.pdf(path=str(SITE / "Jia-Ying-Su-CV.pdf"), format="A4", print_background=True, prefer_css_page_size=True)
        await browser.close()

asyncio.run(main())
