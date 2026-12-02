import sys, json, subprocess; sys.path.insert(0,'/home/claude/uret')
from skin import overlay, JS, TEX, GEST
from spr import envelope, mouth_track
from playwright.sync_api import sync_playwright
mode=sys.argv[1] if len(sys.argv)>1 else 'sheet'
AUD='/home/claude/karakter/test/ses.wav'; DUR=13.6; FPS=30
ENV=envelope(AUD,intro=0); MOUTH=mouth_track(ENV)
base="const $=id=>document.getElementById(id);const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),p=(t,a,d)=>cl((t-a)/d);const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;const L=(a,b,k)=>a+(b-a)*k;"
if mode=='sheet':
    names=list(GEST); W,H=2000,1700
    cv=''.join(f'<canvas id="c{i}" width="{W}" height="{H}" style="position:absolute;left:0;top:0"></canvas>' for i in range(len(names)))
    ov=''.join(overlay(f'k{i}') for i in range(len(names)))
    lbl=''.join(f'<text x="{200+(i%5)*400}" y="{820+(i//5)*830}" font-size="34" text-anchor="middle" font-family="sans-serif">{n}</text>' for i,n in enumerate(names))
    calls=''.join(f"skInit('k{i}',$('c{i}'),TEXU);" for i in range(len(names)))
    seek=''.join(f"SKIN('k{i}',3.0,{{x:{200+(i%5)*400},y:{780+(i//5)*830},s:.6,g:[[0,'{n}']],talk:0}});" for i,n in enumerate(names))
    html=f'<html><body style="margin:0;background:#f3efe4;width:{W}px;height:{H}px;position:relative">{cv}<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">{ov}{lbl}</svg><script>{base}const TEXU="{TEX()}";{JS}{calls}window.go=()=>{{{seek}}};</script></body></html>'
    open('sheet4.html','w').write(html)
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':W,'height':H})
        pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:print('C',m.text))
        pg.goto('file:///home/claude/karakter/test/sheet4.html'); pg.wait_for_function(f'window.SK_READY=={len(names)}',timeout=20000)
        pg.evaluate('go()'); pg.screenshot(path='sheet4.png'); b.close()
else:
    scene=r'''
const G=[[0,'rest'],[1.5,'anlat'],[3.3,'goster'],[5.2,'rest'],[6.4,'acik'],[8.3,'bas'],[10.0,'rest'],[10.8,'salla'],[12.4,'rest']];
function seek(t){ SKIN('k',t,{x:540,y:1560,s:1.05,g:G,look:(t>3.4&&t<5.2)?[9,0]:[0,0]}); }'''
    html=f'''<html><body style="margin:0;background:#f3efe4;width:1080px;height:1920px;position:relative">
<svg width="1080" height="1920" style="position:absolute;left:0;top:0"><path d="M0 1560 H1080" stroke="#1c1b18" stroke-width="10"/></svg>
<canvas id="cv" width="1080" height="1920" style="position:absolute;left:0;top:0"></canvas>
<svg width="1080" height="1920" style="position:absolute;left:0;top:0">{overlay('k')}</svg>
<script>{base}const ENV={json.dumps(ENV)};const MOUTH={json.dumps(MOUTH)};{JS}skInit('k',$('cv'),"{TEX()}");{scene}</script></body></html>'''
    open('test4.html','w').write(html)
    ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','_s4.mp4'],stdin=subprocess.PIPE)
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':1080,'height':1920})
        pg.on('pageerror',lambda e:print('ERR',e)); pg.goto('file:///home/claude/karakter/test/test4.html'); pg.wait_for_function('window.SK_READY==1',timeout=20000)
        for f in range(int(DUR*FPS)):
            pg.evaluate(f'seek({f/FPS})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
        b.close()
    ff.stdin.close(); ff.wait(); subprocess.run(['ffmpeg','-y','-v','error','-i','_s4.mp4','-i',AUD,'-c:v','copy','-c:a','aac','-shortest','bilim_test.mp4']); print('ok')
