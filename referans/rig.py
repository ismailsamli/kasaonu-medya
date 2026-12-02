# Ana karakter iskeleti: çizimden kesilmiş kafa/gövde/bacak + kodla çizilmiş kollar.
# Koordinatlar host_ana.png pikselleri (423x1146). Orijin: ayak ortası.
from spr import uri, HOST
INK = '#1b1816'; SW = '#2f2f2f'; SW2 = '#3c3c3c'; SKIN = '#f7d2b5'; SKIN2 = '#e4ae8d'
PARTS = {'kafa': (0, 0, 423, 475), 'govde': (95, 425, 225, 375), 'bacakL': (60, 735, 202, 411), 'bacakR': (195, 735, 228, 411)}
SH = {'L': (122, 505), 'R': (294, 512)}
HIP = {'L': (150, 790), 'R': (255, 790)}
NECK = (213, 452)
UP, FORE, WID = 150, 140, 64

def _img(name):
    x, y, w, h = PARTS[name]
    return f'<image href="{uri("rig_" + name)}" x="{x}" y="{y}" width="{w}" height="{h}"/>'

def _hands(p):
    o = f'stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
    return (
        # rest: gevşek el (aşağı)
        f'<g id="{p}_rest"><path d="M-27 2 Q-32 40 -18 62 Q0 76 18 62 Q32 40 27 2Z" fill="{SKIN}" {o}/>'
        f'<path d="M-8 44 V64 M6 46 V64" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="M24 10 Q38 26 30 40" fill="{SKIN}" {o}/></g>'
        # open: avuç açık, parmaklar ayrık
        f'<g id="{p}_open"><path d="M-26 0 Q-30 30 -22 46 L-34 74 Q-30 82 -22 76 L-10 56 L-12 90 Q-6 98 0 90 L4 58 L10 88 Q18 94 22 86 L16 54 L28 74 Q36 78 34 68 L24 42 Q30 22 26 0Z" fill="{SKIN}" {o}/>'
        f'<path d="M26 14 Q46 18 50 34 Q46 42 36 36 L24 30" fill="{SKIN}" {o}/></g>'
        # point: yumruk + işaret parmağı
        f'<g id="{p}_point"><path d="M-26 2 Q-30 36 -16 52 Q0 60 18 52 Q30 36 26 2Z" fill="{SKIN}" {o}/>'
        f'<path d="M-8 50 L-10 112 Q-2 122 6 112 L8 50" fill="{SKIN}" {o}/><path d="M-20 34 Q-6 40 18 32" fill="none" stroke="{INK}" stroke-width="4"/>'
        f'<path d="M22 18 Q40 26 38 44 Q32 50 24 42" fill="{SKIN}" {o}/></g>'
        # thumb: yumruk + başparmak yukarı (kola dik)
        f'<g id="{p}_thumb"><path d="M-26 2 Q-32 36 -16 54 Q0 62 18 54 Q30 36 26 2Z" fill="{SKIN}" {o}/>'
        f'<path d="M22 26 Q52 20 62 8 Q70 -2 62 -8 Q50 -6 26 6" fill="{SKIN}" {o}/><path d="M-20 26 H14 M-20 40 H12" fill="none" stroke="{INK}" stroke-width="4"/></g>'
        # fist
        f'<g id="{p}_fist"><path d="M-26 2 Q-32 36 -16 54 Q0 62 18 54 Q30 36 26 2Z" fill="{SKIN}" {o}/><path d="M-20 24 H14 M-20 38 H12" fill="none" stroke="{INK}" stroke-width="4"/></g>')

def _arm(id, side):
    sx, sy = SH[side]; w = WID if side == 'L' else WID - 6
    seg = lambda L: (f'<path d="M0 0 V{L}" stroke="{INK}" stroke-width="{w+14}" stroke-linecap="round"/>'
                     f'<path d="M0 0 V{L}" stroke="{SW}" stroke-width="{w}" stroke-linecap="round"/>'
                     f'<path d="M{-w*.18:.0f} 14 V{L-10}" stroke="{SW2}" stroke-width="6" stroke-linecap="round"/>')
    return (f'<g id="{id}_a{side}" transform="translate({sx} {sy})">{seg(UP)}'
            f'<g id="{id}_f{side}" transform="translate(0 {UP})">{seg(FORE)}'
            f'<path d="M{-w/2+2} {FORE-6} H{w/2-2}" stroke="#262626" stroke-width="10"/>'
            f'<g id="{id}_h{side}" transform="translate(0 {FORE+8})">{_hands(id + "_h" + side)}</g></g></g>')

def rig(id, h):
    c = HOST; k = h / c['H']; mx, my = c['mouth']; ink = c['ink']
    mouths = (
        f'<path id="{id}_m0" d="M-45 -9 Q-6 24 45 -3" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round"/>'
        f'<g id="{id}_m1"><path d="M-32 -7 Q-4 28 32 -5 Q0 3 -32 -7Z" fill="#4a1510" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/></g>'
        f'<g id="{id}_m2"><path d="M-40 -9 Q-4 46 40 -7 Q0 1 -40 -9Z" fill="#4a1510"/><ellipse cx="0" cy="20" rx="17" ry="7" fill="#e07a7a"/>'
        f'<path d="M-40 -9 Q-4 46 40 -7 Q0 1 -40 -9Z" fill="none" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/></g>'
        f'<g id="{id}_m3"><path d="M-44 -11 Q-4 62 44 -9 Q0 -1 -44 -11Z" fill="#4a1510"/><ellipse cx="0" cy="30" rx="20" ry="9" fill="#e07a7a"/>'
        f'<path d="M-38 -9 Q0 -2 38 -7 L35 3 Q0 9 -35 2Z" fill="#fff"/>'
        f'<path d="M-44 -11 Q-4 62 44 -9 Q0 -1 -44 -11Z" fill="none" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/></g>'
        f'<path id="{id}_m4" d="M-48 -12 Q-4 36 48 -6" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    lids = ''.join(f'<g id="{id}_l{i}"><ellipse cx="{x}" cy="{y}" rx="{rx+3}" ry="{ry+3}" fill="{c["skin"]}"/>'
                   f'<path d="M{x-rx} {y+4} Q{x} {y+16} {x+rx} {y+2}" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/></g>'
                   for i, (x, y, rx, ry) in enumerate(c['eyes']))
    nx, ny = NECK
    return (f'<g id="{id}"><ellipse id="{id}_sh" cx="0" cy="-4" rx="{c["W"]*k*.42:.0f}" ry="15" fill="#1c1b18" opacity=".16"/>'
            f'<g id="{id}_fl"><g transform="scale({k:.5f}) translate({-c["W"]/2} {-c["H"]})"><g id="{id}_body">'
            f'{_arm(id, "R")}'
            f'<g id="{id}_lR" transform="translate({HIP["R"][0]} {HIP["R"][1]})"><g transform="translate({-HIP["R"][0]} {-HIP["R"][1]})">{_img("bacakR")}</g></g>'
            f'<g id="{id}_lL" transform="translate({HIP["L"][0]} {HIP["L"][1]})"><g transform="translate({-HIP["L"][0]} {-HIP["L"][1]})">{_img("bacakL")}</g></g>'
            f'<g id="{id}_up">'
            f'<g id="{id}_hd" transform="translate({nx} {ny})"><g transform="translate({-nx} {-ny})">{_img("kafa")}{lids}<g transform="translate({mx} {my})">{mouths}</g></g></g>'
            f'{_img("govde")}{_arm(id, "L")}</g></g></g></g></g>')

GEST = {  # [omuz, dirsek, el, el açısı]
    'rest':  {'L': [6, -4, 'rest', 0], 'R': [-4, 4, 'rest', 0]},
    'acik':  {'L': [42, 78, 'open', 0], 'R': [-42, -78, 'open', 0]},    # iki el açık: "nasıl yani?"
    'anlat': {'L': [26, 118, 'open', 0], 'R': [-4, 4, 'rest', 0]},     # tek elle anlatma
    'goster':{'L': [-82, -14, 'point', 0], 'R': [-4, 4, 'rest', 0]},   # sağdakini gösterme
    'yukari':{'L': [150, 24, 'point', 0], 'R': [-4, 4, 'rest', 0]},    # yukarı işaret / dikkat
    'bas':   {'L': [30, 125, 'thumb', 115], 'R': [-4, 4, 'rest', 0]},  # başparmak yukarı
    'dusun': {'L': [-22, -160, 'fist', 0], 'R': [-4, 4, 'rest', 0]},   # el çenede
}

JS = r'''
const GEST=__GEST__;
function _ga(name){return GEST[name]||GEST.rest}
function RIG(id,t,o){
  // o: {x,y,s,show,face(1/-1),walk(0..1),g:[[t,'ad'],...],talk}
  const d=Object.assign({x:230,y:1262,s:1,show:1,face:1,walk:0,g:[[0,'rest']],talk:1,nod:1},o);
  const $$=k=>document.getElementById(id+k), T=(k,v)=>{const e=$$(k); if(e) e.setAttribute('transform',v)};
  const e=document.getElementById(id); e.style.display=d.show?'':'none'; if(!d.show) return;
  // jest geçişi
  let cur=d.g[0][1], prev=cur, t0=-9; for(const [tt,n] of d.g){ if(t>=tt){prev=cur; cur=n; t0=tt} }
  const k=io(p(t,t0,.38)); const A=_ga(prev), Bq=_ga(cur);
  const ang=(s,i)=>L(A[s][i],Bq[s][i],k);
  const ph=t*7.5, w=d.walk;
  const sw=Math.sin(ph)*w, bob=-Math.abs(Math.sin(ph))*12*w;
  const br=Math.sin(t*2.2);
  e.setAttribute('transform',`translate(${d.x} ${d.y}) scale(${d.s})`);
  T('_fl',`scale(${d.face} 1)`);
  T('_body',`translate(0 ${bob})`);
  T('_lL',`translate(150 790) rotate(${13*sw})`); T('_lR',`translate(255 790) rotate(${-13*sw})`);
  T('_up',`translate(0 ${-3*br})`);
  const i=Math.floor(t*30), env=(typeof ENV!=='undefined'&&i>=0&&i<ENV.length)?ENV[i]:0;
  T('_hd',`translate(213 452) rotate(${(d.nod?env*3:0)+Math.sin(t*1.4)*1.5})`);
  ['L','R'].forEach(s=>{
    const a1=ang(s,0)+(s==='L'?1:-1)*16*sw*(cur==='rest'?1:.3), a2=ang(s,1)+(cur!=='rest'?Math.sin(t*3+(s==='L'?0:1))*3:0);
    T('_a'+s,`translate(${s==='L'?122:294} ${s==='L'?505:512}) rotate(${a1})`); T('_f'+s,`translate(0 150) rotate(${a2})`);
    T('_h'+s,`translate(0 148) rotate(${(k<.5?A:Bq)[s][3]})`);
    const hn=(k<.5?A:Bq)[s][2];
    ['rest','open','point','thumb','fist'].forEach(n=>{const h=$$('_h'+s+'_'+n); if(h) h.style.display=(n===hn)?'':'none'});
  });
  const m=(d.talk&&typeof MOUTH!=='undefined'&&i>=0&&i<MOUTH.length)?MOUTH[i]:(d.smile?4:0);
  for(let q=0;q<5;q++){const mm=$$('_m'+q); if(mm) mm.style.display=(q===m)?'':'none'}
  const bl=((t+.7)%3.9)<.12; [0,1].forEach(q=>{$$('_l'+q).style.display=bl?'':'none'});
}
'''
import json
JS = JS.replace('__GEST__', json.dumps(GEST))
