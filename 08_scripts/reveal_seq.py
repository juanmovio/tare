#!/usr/bin/env python3
"""Secuencia PNG de la pantalla 'reveal' (el momento tare) para textura animada en Blender."""
import os
from playwright.sync_api import sync_playwright
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','02_app')
O=os.path.join(D,'pantallas','reveal'); os.makedirs(O,exist_ok=True)
N=90
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=3)
    pg.goto('file://'+os.path.abspath(os.path.join(D,'app.html'))+'#reveal'); pg.reload(); pg.wait_for_timeout(300)
    for i in range(N):
        pg.evaluate(f'setT({i/(N-1)})')
        pg.locator('#reveal').screenshot(path=os.path.join(O,f'reveal_{i+1:04d}.png'))
    b.close()
print('ok')
