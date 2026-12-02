import sys, json, subprocess; sys.path.insert(0,'/home/claude/uret')
from rig3 import rig, JS
from spr import envelope, mouth_track
from playwright.sync_api import sync_playwright
AUD='/home/claude/karakter/test/ses.wav'; DUR=13.6; FPS=30
subprocess.run(['ffmpeg','-y','-v','error','-i','/home/claude/ses/demo_in.wav','-t',str(DUR-.3),'-af','afade=t=out:st=12.9:d=0.4',AUD])
ENV=envelope(AUD,intro=0); MOUTH=mouth_track(ENV)
svg=f'''<svg width="1080" height="1920" viewBox="0 0 1080 1920"><rect width="1080" height="1920" fill="#f3efe4"/>
<path d="M0 1500 H1080" stroke="#1c1b18" stroke-width="10"/>{rig('h',900)}</svg>'''
scene=r'''
const G=[[0,'rest'],[1.5,'anlat'],[3.2,'goster'],[5.0,'rest'],[6.8,'acik'],[8.5,'bas'],[10,'rest'],[11.8,'salla']];
function seek(t){
  const w1=p(t,5.0,1.6), w2=p(t,10,1.6);
  const x=t<10?L(440,640,io(w1)):L(640,420,io(w2));
  const walking=(t>5.0&&t<6.6)||(t>10&&t<11.6);
  RIG('h',t,{x:x,y:1500,face:(t>10&&t<11.7)?-1:1,walk:walking?1:0,g:G,look:t>3.2&&t<5?[10,0]:[0,0]});
}'''
base="const $=id=>document.getElementById(id);const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),p=(t,a,d)=>cl((t-a)/d);const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;const L=(a,b,k)=>a+(b-a)*k;"
html=f'<html><body style="margin:0">{svg}<script>{base}const ENV={json.dumps(ENV)};const MOUTH={json.dumps(MOUTH)};{JS}{scene}seek(0);</script></body></html>'
open('test3.html','w').write(html)
ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','_sessiz.mp4'],stdin=subprocess.PIPE)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.on('pageerror',lambda e:print('ERR',e)); pg.goto('file:///home/claude/karakter/test/test3.html'); pg.wait_for_timeout(400)
    for f in range(int(DUR*FPS)):
        pg.evaluate(f'seek({f/FPS})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
    b.close()
ff.stdin.close(); ff.wait(); subprocess.run(['ffmpeg','-y','-v','error','-i','_sessiz.mp4','-i',AUD,'-c:v','copy','-c:a','aac','-shortest','karakter_test.mp4']); print('ok')
