# Karakter sprite yardımcıları: PNG/WebP pozları SVG'ye gömer, JS ile canlandırır.
import base64, subprocess, numpy as np
from pathlib import Path
D = Path('/home/claude/uret/spr')
_cache = {}
def uri(name):
    if name not in _cache:
        _cache[name] = 'data:image/webp;base64,' + base64.b64encode((D / f'{name}.webp').read_bytes()).decode()
    return _cache[name]

def size(name):
    from PIL import Image
    return Image.open(D / f'{name}.webp').size

def sprite(id, name, h, clip=None, shadow=True):
    """Orijin alt-orta. clip: 'floor' ise y>0 kısmı kırpılır (göğüs çekimleri)."""
    w0, h0 = size(name); w = w0 * h / h0
    c = f' clip-path="url(#{clip})"' if clip else ''
    sh = f'<ellipse cx="0" cy="-4" rx="{w*.38:.0f}" ry="14" fill="#1c1b18" opacity=".16"/>' if shadow and not clip else ''
    return (f'<g id="{id}">{sh}<g id="{id}_i"{c}><image href="{uri(name)}" x="{-w/2:.1f}" y="{-h:.1f}" width="{w:.1f}" height="{h:.1f}"/></g></g>')

CLIPS = '<defs><clipPath id="cf" clipPathUnits="userSpaceOnUse"><rect x="-600" y="-2000" width="1200" height="2000"/></clipPath></defs>'

def envelope(wav, fps=30, intro=0.1):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
    x = np.frombuffer(r, np.int16).astype(float) / 32768
    hop = 16000 // fps; n = len(x) // hop
    e = np.array([np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2)) for i in range(n)])
    e = e / (np.percentile(e, 95) + 1e-9); e = np.clip(e, 0, 1.2)
    sm = np.convolve(e, np.ones(3) / 3, mode='same')
    pad = [0.0] * int(intro * fps)
    return [round(float(v), 3) for v in pad + list(sm)]

# JS: S(id,t,o) — o:{x,y,s,show,t0(giriş),flip,rot,env,sq}
JS = r'''
const ENVF=t=>{const i=Math.floor(t*30);return (typeof ENV!=='undefined'&&i>=0&&i<ENV.length)?ENV[i]:0};
function S(id,t,o){
  const d=Object.assign({x:470,y:1262,s:1,show:1,t0:-9,t1:1e9,flip:1,rot:0,env:1,pop:1,idle:1,dx:0},o);
  const e=document.getElementById(id); if(!e) return;
  if(!d.show||t<d.t0||t>d.t1+.25){e.style.display='none';return} e.style.display='';
  const kin=d.pop?ob(p(t,d.t0,.32)):1, kout=1-io(p(t,d.t1,.25));
  const v=ENVF(t)*d.env;
  const br=d.idle?Math.sin(t*2.6+d.x*.01):0;
  const sy=(1+.014*br+.035*v)*(t<d.t0+.32?L(.7,1,oc(p(t,d.t0,.32))):1), sx=(1-.008*br-.012*v)*(t<d.t0+.32?L(1.25,1,oc(p(t,d.t0,.32))):1);
  const k=kin*kout;
  e.setAttribute('transform',`translate(${d.x+d.dx} ${d.y}) rotate(${d.rot+(d.idle?Math.sin(t*1.3+d.x)*1.2:0)}) scale(${d.s*k*sx*d.flip} ${d.s*k*sy})`);
}
'''
