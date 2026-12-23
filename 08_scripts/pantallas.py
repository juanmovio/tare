#!/usr/bin/env python3
"""Exporta las pantallas de 02_app/app.html a PNG @3x (1170x2532)."""
import os, sys
from playwright.sync_api import sync_playwright
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','02_app')
IDS=sys.argv[1:] or ['today','tare','add','subs','week','today-dark','splash','onboarding','lock']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=3)
    for i in IDS:
        pg.goto('file://'+os.path.abspath(os.path.join(D,'app.html'))+'#'+i); pg.reload(); pg.wait_for_timeout(250)
        pg.locator('#'+i).screenshot(path=os.path.join(D,'pantallas',f'{i}.png'))
        print(i)
    b.close()
