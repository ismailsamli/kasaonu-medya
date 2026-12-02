# Karakter iskeleti v3: T-pozu çiziminden kesilmiş parçalar + çizilmiş el sayfasından eller.
# Koordinatlar: T-pozu görseli pikselleri (896x1200). Orijin ayak ortası (480,1180).
import json
from spr import uri
KARAKTER = {
  't': {  # ana karakter (siyah kazak)
    'box': json.load(open('/home/claude/karakter/v3/kutular_t.json')),
    'hands': json.load(open('/home/claude/karakter/v3/eller_t.json')),
    'piv': {'omuzL': (372, 566), 'dirsekL': (262, 577), 'bilekL': (166, 589),
            'omuzR': (582, 566), 'dirsekR': (690, 575), 'bilekR': (752, 585),
            'kalcaL': (390, 870), 'dizL': (383, 1000), 'kalcaR': (505, 870), 'dizR': (512, 1000), 'boyun': (505, 520)},
    'eyes': [((463, 379), 36, 9.5), ((592, 373), 34, 9.5)], 'lids': [((463, 379), 40), ((592, 373), 38)],
    'mouth': (524, 455), 'mscale': 1.15, 'skin': '#f5cfae', 'hs': .5, 'foot': (480, 1180), 'H': 1100},
}
INK = '#1a1614'

def _img(P, n, c):
    x, y, w, h = c['box'][n]
    return f'<image href="{uri(P + "_" + n)}" x="{x}" y="{y}" width="{w}" height="{h}"/>'

def _piv(id, xy, inner):
    x, y = xy
    return f'<g id="{id}" transform="translate({x} {y})"><g transform="translate({-x} {-y})">{inner}</g></g>'

def _hand(P, id, s, c):
    out = ''
    for n, m in c['hands'].items():
        bx, by, bw, bh = m['box']; ox, oy = m['o']
        mir = ' scale(-1 1)' if (s == 'R') == (n in ('rest', 'palm', 'wave')) else ''
        out += (f'<g id="{id}_h{s}_{n}"><g transform="scale({c["hs"]}){mir} rotate({m["rot"]}) translate({-ox} {-oy})">'
                f'<image href="{uri(P + "_el_" + n)}" x="{bx}" y="{by}" width="{bw}" height="{bh}"/></g></g>')
    return out

def _arm(P, id, s, c):
    pv = c['piv']; wx, wy = pv['bilek' + s]
    hand = f'<g id="{id}_w{s}" transform="translate({wx} {wy})">{_hand(P, id, s, c)}</g>'
    fore = _piv(f'{id}_f{s}', pv['dirsek' + s], _img(P, 'altkol' + s, c) + hand)
    return _piv(f'{id}_a{s}', pv['omuz' + s], _img(P, 'ustkol' + s, c) + fore)

def _leg(P, id, s, c):
    pv = c['piv']
    return _piv(f'{id}_t{s}', pv['kalca' + s], _img(P, f'bacak{s}U', c) + _piv(f'{id}_k{s}', pv['diz' + s], _img(P, f'bacak{s}D', c)))

def rig(id, h, P='t'):
    c = KARAKTER[P]; k = h / c['H']; fx, fy = c['foot']; mx, my = c['mouth']; ms = c['mscale']
    ink = INK
    mouths = (
        f'<path id="{id}_m0" d="M-48 -8 Q-6 26 48 -4" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round"/>'
        f'<g id="{id}_m1"><path d="M-34 -6 Q-2 30 34 -4 Q0 4 -34 -6Z" fill="#4a1510" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/></g>'
        f'<g id="{id}_m2"><path d="M-42 -8 Q-2 48 42 -6 Q0 2 -42 -8Z" fill="#4a1510"/><ellipse cx="0" cy="21" rx="18" ry="7" fill="#e07a7a"/>'
        f'<path d="M-42 -8 Q-2 48 42 -6 Q0 2 -42 -8Z" fill="none" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/></g>'
        f'<g id="{id}_m3"><path d="M-46 -10 Q-2 64 46 -8 Q0 0 -46 -10Z" fill="#4a1510"/><ellipse cx="0" cy="32" rx="21" ry="9" fill="#e07a7a"/>'
        f'<path d="M-40 -8 Q0 -1 40 -6 L37 4 Q0 10 -37 3Z" fill="#fff"/>'
        f'<path d="M-46 -10 Q-2 64 46 -8 Q0 0 -46 -10Z" fill="none" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/></g>'
        f'<path id="{id}_m4" d="M-54 -12 Q-4 42 54 -8" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
        f'<g id="{id}_m5"><ellipse cx="0" cy="10" rx="16" ry="21" fill="#4a1510" stroke="{ink}" stroke-width="6"/></g>')
    eyes = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/><circle id="{id}_p{i}" cx="{x}" cy="{y}" r="{pr}" fill="{ink}"/>'
                   for i, ((x, y), r, pr) in enumerate(c['eyes']))
    lids = ''.join(f'<g id="{id}_l{i}"><circle cx="{x}" cy="{y}" r="{r+2}" fill="{c["skin"]}" stroke="{ink}" stroke-width="5"/>'
                   f'<path d="M{x-r+6} {y+2} Q{x} {y+14} {x+r-6} {y+2}" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/></g>'
                   for i, ((x, y), r) in enumerate(c['lids']))
    head = _img(P, 'kafa', c) + eyes + lids + f'<g transform="translate({mx} {my}) scale({ms})">{mouths}</g>'
    return (f'<g id="{id}"><ellipse cx="0" cy="-4" rx="{170*k:.0f}" ry="16" fill="#1c1b18" opacity=".16"/>'
            f'<g id="{id}_fl"><g transform="scale({k:.5f}) translate({-fx} {-fy})"><g id="{id}_body">'
            + _leg(P, id, 'R', c) + _leg(P, id, 'L', c)
            + f'<g id="{id}_up">' + _piv(f'{id}_hd', c['piv']['boyun'], head) + _img(P, 'govde', c)
            + _arm(P, id, 'L', c) + _arm(P, id, 'R', c) + '</g></g></g></g></g>')

# Jestler: kol başına [omuz, dirsek, bilek, el]. Açılar T-pozuna göre (L kolu -x, R kolu +x yönünde).
GEST = {
    'rest':   {'L': [-80, -6, 0, 'rest'], 'R': [80, 6, 0, 'rest']},
    'anlat':  {'L': [-62, 100, -10, 'palm'], 'R': [80, 6, 0, 'rest']},
    'acik':   {'L': [-42, 82, -5, 'palm'], 'R': [42, -82, 5, 'palm']},
    'goster': {'L': [-80, -6, 0, 'rest'], 'R': [-12, -4, 0, 'point']},
    'gosterL':{'L': [12, 4, 0, 'point'], 'R': [80, 6, 0, 'rest']},
    'bas':    {'L': [-80, -6, 0, 'rest'], 'R': [72, -96, 0, 'thumb']},
    'salla':  {'L': [-80, -6, 0, 'rest'], 'R': [-22, -62, 0, 'wave']},
    'yumruk': {'L': [-80, -6, 0, 'rest'], 'R': [68, -136, 0, 'fist']},
}
JS = r'''
const GEST=__GEST__, PIV=__PIV__;
const _bk=x=>{const c1=1.3,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
function RIG(id,t,o){
  const d=Object.assign({x:470,y:1262,s:1,show:1,face:1,walk:0,g:[[0,'rest']],talk:1,look:[0,0],exp:'',P:'t'},o);
  const pv=PIV[d.P];
  const $$=k=>document.getElementById(id+k), T=(k,v)=>{const e=$$(k); if(e) e.setAttribute('transform',v)};
  const e=document.getElementById(id); e.style.display=d.show?'':'none'; if(!d.show) return;
  let cur=d.g[0][1], prev=cur, t0=-9; for(const [tt,n] of d.g){ if(t>=tt){prev=cur; cur=n; t0=tt} }
  const A=GEST[prev]||GEST.rest, Bq=GEST[cur]||GEST.rest;
  const kj=lag=>{const x=p(t,t0+lag,.45); return x<=0?0:_bk(x)};
  const i=Math.floor(t*30), env=(typeof ENV!=='undefined'&&i>=0&&i<ENV.length)?ENV[i]:0;
  const w=d.walk, ph=t*7;
  const bob=w?-Math.abs(Math.sin(ph))*16*w:0;
  e.setAttribute('transform',`translate(${d.x} ${d.y}) scale(${d.s})`);
  T('_fl',`scale(${d.face} 1)`);
  T('_body',`translate(0 ${bob}) rotate(${w*3},480,1180)`);
  const P2=(k)=>pv[k];
  // önden yürüyüş: bacaklar sırayla kalkar (diz bükümü), hafif salınım
  const liftL=Math.max(0,Math.sin(ph))*w, liftR=Math.max(0,-Math.sin(ph))*w;
  T('_tL',`translate(${P2('kalcaL')}) rotate(${liftL*5})`); T('_kL',`translate(${P2('dizL')}) rotate(${-liftL*12})`);
  T('_tR',`translate(${P2('kalcaR')}) rotate(${-liftR*5})`); T('_kR',`translate(${P2('dizR')}) rotate(${liftR*12})`);
  const br=Math.sin(t*2.1);
  T('_up',`translate(0 ${-3*br})`);
  T('_hd',`translate(${P2('boyun')}) rotate(${env*2.5+Math.sin(t*1.3)*1.3+(w?Math.sin(ph*2)*1.5:0)})`);
  ['L','R'].forEach(s=>{
    const a=[0,1,2].map(j=>L(A[s][j],Bq[s][j],kj(j*.07)));
    const rest=(Bq[s][3]==='rest');
    const swing=rest?Math.sin(ph+(s==='L'?0:Math.PI))*3*w:0;
    const beat=(!rest&&(cur==='anlat'||cur==='acik'))?env*7*(s==='L'?1:-1):0;
    T('_a'+s,`translate(${P2('omuz'+s)}) rotate(${a[0]+swing+(rest?Math.sin(t*1.9+(s==='L'?0:2))*1.2:0)})`);
    T('_f'+s,`translate(${P2('dirsek'+s)}) rotate(${a[1]+beat})`);
    T('_w'+s,`translate(${P2('bilek'+s)}) rotate(${(s==='L'?90:-90)+a[2]+Math.sin(t*2.3)*2})`);
    const hn=(kj(.12)<.5?A:Bq)[s][3];
    ['point','palm','thumb','fist','rest','wave'].forEach(n=>{const h=$$('_h'+s+'_'+n); if(h) h.style.display=(n===hn)?'':'none'});
  });
  const EY=__EYES__[d.P];
  EY.forEach(([[x,y],r,pr],q)=>{const pe=$$('_p'+q); pe.setAttribute('cx',x+d.look[0]); pe.setAttribute('cy',y+d.look[1])});
  let m=(d.talk&&typeof MOUTH!=='undefined'&&i>=0&&i<MOUTH.length)?MOUTH[i]:0;
  if(d.exp==='gul'&&m===0) m=4; if(d.exp==='sas'&&m===0) m=5;
  for(let q=0;q<6;q++){const mm=$$('_m'+q); if(mm) mm.style.display=(q===m)?'':'none'}
  const bl=((t+.7)%3.9)<.12; [0,1].forEach(q=>{$$('_l'+q).style.display=bl?'':'none'});
}
'''
JS = (JS.replace('__GEST__', json.dumps(GEST))
        .replace('__PIV__', json.dumps({P: {k: f'{v[0]} {v[1]}' for k, v in c['piv'].items()} for P, c in KARAKTER.items()}))
        .replace('__EYES__', json.dumps({P: c['eyes'] for P, c in KARAKTER.items()})))
