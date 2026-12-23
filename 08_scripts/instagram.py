#!/usr/bin/env python3
"""tare: feed de Instagram (9 posts de 1080x1350, en grilla de 3x3). HTML → PNG."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from editoriales import CSS, svg_inline
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '01_identidad', 'instagram')
IMG = '../../05_behance/img/'
css = CSS.replace('../fonts/', '../../fonts/') + '.p{width:1080px;height:1350px}'
def post(n, clase, body):
    open(os.path.join(D, f'tare-ig-{n:02d}.html'), 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="p {clase}" id="p">{body}</div></body></html>')
cover = lambda img, pos='center': f'<img src="{IMG}{img}" style="position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover;object-position:{pos}">'
post(1, 'ink', f'<div class="a" style="left:50%;top:50%;transform:translate(-50%,-50%)">{svg_inline("tare-lockup-paper", 560)}</div><div class="a mono g" style="left:80px;bottom:80px">Personal finance, tared.</div><div class="a mono g" style="right:80px;bottom:80px">01</div>')
post(2, 'paper', '<div class="a mono g" style="left:80px;top:80px">Every month</div><div class="a h1" style="left:80px;top:470px;font-size:132px">Your bank<br>says $4,920.</div><div class="a mono g" style="right:80px;bottom:80px">02</div>')
post(3, 'paper', '<div class="a mono g" style="left:80px;top:80px">But</div><div class="a h1" style="left:80px;top:470px;font-size:132px">Only <span class="r">$1,284</span><br>is yours.</div><div class="a mono g" style="right:80px;bottom:80px">03</div>')
post(4, 'ink', cover('tare-03-escultura-oscuro-v2.jpg', '30% center') + '<div class="a mono" style="left:80px;bottom:80px;color:#F4F3EF">[•] the container, and the net.</div>')
post(5, 'fog', '<div class="a mono" style="left:80px;top:80px">tare /tɛər/ <span class="g">· noun</span></div><div class="a h2" style="left:80px;top:420px;width:900px;font-size:78px">The weight of the container, deducted to find the net weight of what\'s inside.</div><div class="a mono g" style="right:80px;bottom:80px">05</div>')
post(6, 'fog', cover('tare-02-trio-cenital-v2.jpg', 'center'))
post(7, 'paper', '<div class="a" style="left:50%;top:50%;width:260px;height:260px;margin:-130px 0 0 -130px;border-radius:50%;background:#FF5A36"></div><div class="a mono g" style="left:80px;top:80px">This is your money.</div><div class="a mono g" style="left:80px;bottom:80px">The rest is the tare.</div><div class="a mono g" style="right:80px;bottom:80px">07</div>')
post(8, 'paper', cover('tare-01-heroe-v2.jpg', 'center'))
post(9, 'ink', f'<div class="a" style="left:50%;top:44%;transform:translate(-50%,-50%)"><img src="../logo/tare-app-icon.png" style="width:300px;display:block;border-radius:68px;box-shadow:0 0 0 1px #2A2A28"></div><div class="a mono g" style="left:0;width:1080px;text-align:center;top:860px">only what\'s yours.</div><div class="a mono g" style="left:0;width:1080px;text-align:center;bottom:80px">Coming soon</div>')
if __name__ == '__main__':
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=1)
        for i in range(1, 10):
            f = os.path.abspath(os.path.join(D, f'tare-ig-{i:02d}.html')); pg.goto('file://' + f); pg.wait_for_timeout(300)
            pg.locator('#p').screenshot(path=f.replace('.html', '.png'))
        b.close()
