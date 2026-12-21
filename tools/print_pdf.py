# Usage: python3 print_pdf.py <url or file://path> <out.pdf>   (headless Chrome via Playwright; print media, A4)
import sys
from playwright.sync_api import sync_playwright
url,out=sys.argv[1],sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(); pg.goto(url); pg.wait_for_timeout(2500)
    pg.emulate_media(media='print')
    pg.pdf(path=out,format='A4',print_background=True)
    b.close()
