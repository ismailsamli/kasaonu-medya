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

# ---- Konuşan sunucu (ana karakter, ağız sese göre) ----
HOST = {'name': 'host_ana', 'W': 423, 'H': 1146, 'mouth': (270, 381),
        'eyes': [(211, 300, 38, 40), (331, 293, 34, 38)], 'skin': '#f7d2b5', 'ink': '#2b2019'}

def host(id, h):
    c = HOST; k = h / c['H']; mx, my = c['mouth']; ink = c['ink']
    mouths = (
        f'<path id="{id}_m0" d="M-45 -9 Q-6 24 45 -3" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round"/>'
        f'<g id="{id}_m1"><path d="M-32 -7 Q-4 28 32 -5 Q0 3 -32 -7Z" fill="#4a1510" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/></g>'
        f'<g id="{id}_m2"><path d="M-40 -9 Q-4 46 40 -7 Q0 1 -40 -9Z" fill="#4a1510"/><ellipse cx="0" cy="20" rx="17" ry="7" fill="#e07a7a"/>'
        f'<path d="M-40 -9 Q-4 46 40 -7 Q0 1 -40 -9Z" fill="none" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/></g>'
        f'<g id="{id}_m3"><path d="M-44 -11 Q-4 62 44 -9 Q0 -1 -44 -11Z" fill="#4a1510"/><ellipse cx="0" cy="30" rx="20" ry="9" fill="#e07a7a"/>'
        f'<path d="M-38 -9 Q0 -2 38 -7 L35 3 Q0 9 -35 2Z" fill="#fff"/>'
        f'<path d="M-44 -11 Q-4 62 44 -9 Q0 -1 -44 -11Z" fill="none" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/></g>')
    lids = ''.join(f'<g id="{id}_l{i}"><ellipse cx="{x}" cy="{y}" rx="{rx+3}" ry="{ry+3}" fill="{c["skin"]}"/>'
                   f'<path d="M{x-rx} {y+4} Q{x} {y+16} {x+rx} {y+2}" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/></g>'
                   for i, (x, y, rx, ry) in enumerate(c['eyes']))
    return (f'<g id="{id}"><ellipse cx="0" cy="-4" rx="{c["W"]*k*.42:.0f}" ry="15" fill="#1c1b18" opacity=".16"/>'
            f'<g transform="scale({k:.5f}) translate({-c["W"]/2} {-c["H"]})"><image href="{uri(c["name"])}" width="{c["W"]}" height="{c["H"]}"/>'
            f'{lids}<g transform="translate({mx} {my})">{mouths}</g></g></g>')

def mouth_track(env, hold=2):
    th = [.10, .32, .62]; out = []; cur = 0; held = 0
    for v in env:
        n = sum(v > x for x in th)
        if n != cur and held >= hold: cur = n; held = 0
        else: held += 1
        out.append(cur)
    return out

JS_HOST = r'''
function HOST(id,t,o){
  const d=Object.assign({x:230,y:1262,s:1,flip:1,show:1,talk:1},o); const e=document.getElementById(id); if(!e) return;
  e.style.display=d.show?'':'none'; if(!d.show) return;
  const br=Math.sin(t*2.2);
  e.setAttribute('transform',`translate(${d.x} ${d.y}) scale(${d.s*d.flip*(1-.003*br)} ${d.s*(1+.006*br)})`);
  const i=Math.floor(t*30), m=(d.talk&&i>=0&&i<MOUTH.length)?MOUTH[i]:0;
  for(let k=0;k<4;k++) document.getElementById(id+'_m'+k).style.display=(k===m)?'':'none';
  const bl=((t+.7)%3.9)<.12; [0,1].forEach(k=>document.getElementById(id+'_l'+k).style.display=bl?'':'none');
}
'''
