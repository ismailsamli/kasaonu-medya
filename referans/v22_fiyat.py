import json, sys, math
from kit import make, box, TAGS, yrn, JS_HEAD, JS_TAIL
B = json.loads(sys.argv[1]); out = sys.argv[2]
segs = json.load(open('/home/claude/uret/metin/fiyat01_segs.json'))
REPL = [("on dolar", "$10"), ("doksan dolar", "$90"), ("İki bin sekizde", "2008'de"), ("yirmi kişiye", "20 kişiye"),
        ("beş farklı", "5 farklı"), ("üç şarap", "3 şarap")]
B['start'] = B['etk']
INK = '#1c1b18'; SKIN = '#E8B98A'; WINE = '#8e1b3a'

def star(cx, r=17):
    pts = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * .45
        pts.append(f'{cx + rr * math.cos(a):.1f},{-rr * math.sin(a):.1f}')
    return ' '.join(pts)

def stars(id):
    return f'<g id="{id}">' + ''.join(f'<polygon id="{id}_{i}" points="{star(-80 + i * 40)}" fill="#d8d3c6" stroke="{INK}" stroke-width="3"/>' for i in range(5)) + '</g>'

BOWL = 'M-38 -135 Q-42 -62 0 -52 Q42 -62 38 -135 Z'
def cglass(id, x, tag, tagfill, tagcol):
    return (f'<g id="{id}" transform="translate({x} 1040) scale(.85)"><g filter="url(#ps)"><path d="{BOWL}" fill="#fbf8f1" stroke="{INK}" stroke-width="5"/></g>'
            f'<g clip-path="url(#bc)"><rect id="{id}w" x="-45" y="-52" width="90" height="0" fill="{WINE}"/></g>'
            f'<path d="{BOWL}" fill="none" stroke="{INK}" stroke-width="5"/><path d="M0 -52 V0" stroke="{INK}" stroke-width="7"/><path d="M-28 0 H28" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
            f'<g id="{id}t" transform="translate(52 -30) rotate(8)"><path d="M-40 -6 L-52 -40" stroke="{INK}" stroke-width="3"/><rect x="-40" y="-24" width="92" height="50" rx="6" fill="{tagfill}" stroke="{INK}" stroke-width="4"/>'
            f'<text x="6" y="12" font-size="32" text-anchor="middle" fill="{tagcol}">{tag}</text></g></g>')

def hglass(id, side):
    tx = -62 if side < 0 else 62
    return (f'<g id="{id}"><path d="M-34 -118 Q-38 -52 0 -42 Q38 -52 34 -118 Z" fill="#fbf8f1" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-31 -88 Q-31 -50 0 -46 Q31 -50 31 -88 Z" fill="{WINE}"/><path d="M0 -42 V26" stroke="{INK}" stroke-width="7"/><path d="M-24 28 H24" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
            f'<g id="{id}t" transform="translate({tx} -8) rotate({-6 * side})"><rect x="-42" y="-24" width="84" height="48" rx="6" id="{id}tb" fill="#FFF8EB" stroke="{INK}" stroke-width="4"/>'
            f'<text id="{id}tt" y="11" font-size="30" text-anchor="middle" fill="{INK}">$10</text></g></g>')

def bottle(id):
    return (f'<g id="{id}"><path d="M-30 -55 Q-30 -78 -12 -90 V-140 H12 V-90 Q30 -78 30 -55 V55 Q30 66 20 66 H-20 Q-30 66 -30 55Z" fill="#3d1f2b" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-25" y="-30" width="50" height="46" fill="#FFF8EB"/><path d="M-12 -140 H12" stroke="#E8B65C" stroke-width="10"/></g>')

def arm(id, side):
    sx = 80 * side; h = 'hL' if side < 0 else 'hR'
    props = hglass('gL' if side < 0 else 'gR', side) + bottle('bL' if side < 0 else 'bR')
    return (f'<g id="{id}" transform="translate({sx} -280)"><path d="M0 0 V115" stroke="{INK}" stroke-width="36" stroke-linecap="round"/>'
            f'<path d="M0 0 V115" stroke="#FFF8EB" stroke-width="25" stroke-linecap="round"/><g id="{h}" transform="translate(0 128)">{props}</g>'
            f'<circle id="{h}c" cx="0" cy="128" r="20" fill="{SKIN}" stroke="{INK}" stroke-width="5"/></g>')

def bott(id, x, col, n):
    return (f'<g id="{id}" transform="translate({x} 1040)"><g filter="url(#ps)"><path d="M-30 -60 Q-30 -84 -12 -96 V-150 H12 V-96 Q30 -84 30 -60 V-6 Q30 0 22 0 H-22 Q-30 0 -30 -6Z" fill="#3d1f2b" stroke="{INK}" stroke-width="5"/></g>'
            f'<rect x="-26" y="-74" width="52" height="50" fill="{col}"/><text y="-36" font-size="34" text-anchor="middle" fill="#FFF8EB">{n}</text></g>')

def brain(id, x, lab, labfill, labcol):
    circ = [(-62, 0, 48), (-24, -36, 50), (26, -34, 50), (66, 2, 44), (24, 32, 46), (-28, 34, 44), (0, 0, 50)]
    st = ''.join(f'<circle cx="{a}" cy="{b}" r="{r + 3}" fill="{INK}"/>' for a, b, r in circ)
    fl = ''.join(f'<circle cx="{a}" cy="{b}" r="{r - 2}" fill="#f2b8c6"/>' for a, b, r in circ)
    return (f'<g id="{id}" transform="translate({x} 760)"><g filter="url(#ps)">{st}</g>{fl}'
            f'<g fill="none" stroke="#c97e93" stroke-width="5" stroke-linecap="round"><path d="M-70 -6 q14 -16 26 0 q12 16 24 0"/><path d="M-10 -40 q16 12 30 -4"/><path d="M20 10 q16 -14 32 2 q10 10 22 0"/><path d="M-40 40 q14 -12 30 2"/></g>'
            f'<circle id="{id}g" cx="8" cy="6" r="44" fill="#ff5a1f" opacity="0"/>'
            f'<g transform="translate(0 135)"><rect x="-60" y="-30" width="120" height="60" rx="8" fill="{labfill}" stroke="{INK}" stroke-width="4"/><text y="14" font-size="38" text-anchor="middle" fill="{labcol}">{lab}</text></g></g>')

ELEMAN = (f'''<g id="elm">
  <rect x="-48" y="-135" width="38" height="125" rx="16" fill="#243139" stroke="{INK}" stroke-width="5"/><rect x="10" y="-135" width="38" height="125" rx="16" fill="#243139" stroke="{INK}" stroke-width="5"/>
  <ellipse cx="-34" cy="-8" rx="34" ry="14" fill="{INK}"/><ellipse cx="34" cy="-8" rx="34" ry="14" fill="{INK}"/>
  <g filter="url(#ps)"><rect x="-80" y="-305" width="160" height="195" rx="42" fill="#FFF8EB" stroke="{INK}" stroke-width="6"/></g>
  <path d="M-60 -252 H60 V-122 Q0 -106 -60 -122 Z" fill="#8A9B7C" stroke="{INK}" stroke-width="5"/>
  <rect x="-44" y="-222" width="88" height="28" rx="5" fill="#FFF8EB"/><text y="-201" font-size="17" text-anchor="middle" fill="{INK}">ELEMAN</text>
  <g id="eHead" transform="translate(0 -385)">
    <rect x="-20" y="70" width="40" height="32" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>
    <circle cx="-88" cy="8" r="17" fill="{SKIN}" stroke="{INK}" stroke-width="5"/><circle cx="88" cy="8" r="17" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>
    <circle r="88" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
    <path d="M-88 -12 Q-92 -98 0 -98 Q92 -98 88 -12 Q70 -58 30 -54 Q4 -74 -26 -52 Q-66 -56 -88 -12Z" fill="{INK}"/>
    <ellipse id="ckL" cx="-52" cy="30" rx="16" ry="10" fill="#ff8a6b" opacity="0"/><ellipse id="ckR" cx="52" cy="30" rx="16" ry="10" fill="#ff8a6b" opacity="0"/>
    <g id="eL"><ellipse cx="-32" cy="-4" rx="17" ry="21" fill="#fff" stroke="{INK}" stroke-width="4"/><circle id="pL" cx="-32" cy="-2" r="8" fill="{INK}"/></g>
    <g id="eR"><ellipse cx="32" cy="-4" rx="17" ry="21" fill="#fff" stroke="{INK}" stroke-width="4"/><circle id="pR" cx="32" cy="-2" r="8" fill="{INK}"/></g>
    <g id="brw" stroke="{INK}" stroke-width="7" stroke-linecap="round"><path id="bwL" d="M-50 -38 L-16 -42"/><path id="bwR" d="M16 -42 L50 -38"/></g>
    <path d="M-2 14 q10 8 0 18" fill="none" stroke="#b07a52" stroke-width="5" stroke-linecap="round"/>
    <path id="mth" d="M-30 34 Q0 60 30 34" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  {arm('aL', -1)}{arm('aR', 1)}
  <g id="qm" transform="translate(100 -560)"><circle r="46" fill="#FFF8EB" stroke="{INK}" stroke-width="5"/><text y="24" font-size="66" text-anchor="middle" fill="#ff5a1f">?</text></g>
  <g id="spk" fill="#E8B65C" stroke="{INK}" stroke-width="3"><path id="sp1" d="M0 -24 L6 -6 L24 0 L6 6 L0 24 L-6 6 L-24 0 L-6 -6Z" transform="translate(-120 -480)"/>
    <path id="sp2" d="M0 -24 L6 -6 L24 0 L6 6 L0 24 L-6 6 L-24 0 L-6 -6Z" transform="translate(125 -500)"/><path id="sp3" d="M0 -24 L6 -6 L24 0 L6 6 L0 24 L-6 6 L-24 0 L-6 -6Z" transform="translate(110 -380)"/></g>
</g>''')

PEOPLE = '<g id="ppl">' + ''.join(
    f'<g id="pp{i}" transform="translate({-160 + (i % 5) * 80} {-120 + (i // 5) * 80})"><circle cy="-22" r="14" fill="{INK}"/><rect x="-16" y="-6" width="32" height="36" rx="12" fill="{"#ff5a1f" if i % 7 == 3 else INK}"/></g>'
    for i in range(20)) + '</g>'

SVG = (r'''<defs><clipPath id="bc"><path d="''' + BOWL + r'''"/></clipPath></defs>
 <g id="pill" transform="translate(470 92)"><rect x="-300" y="-26" width="600" height="52" rx="26" fill="#1c1b18"/><text y="10" font-size="24" text-anchor="middle" fill="#FFF8EB">SONDA: TUZAKTAN ÇIKIŞ ↓</text></g>
 <g id="kc"><g filter="url(#ps)"><rect x="-280" y="-80" width="560" height="160" fill="#243139"/></g><text y="-8" font-size="46" text-anchor="middle" fill="#E8B65C">KALİFORNİYA · 2008</text>
   <text y="48" font-size="30" text-anchor="middle" fill="#FFF8EB">20 KİŞİ · ŞARAP TADIMI</text></g>
 ''' + PEOPLE
     + brain('br1', 400, '$10', '#FFF8EB', INK) + brain('br2', 720, '$90', '#E8B65C', INK) + r'''
 <g id="fmri"><text y="0" font-size="26" text-anchor="middle" fill="#8c8880">BEYİN TARAMASI · PLASSMANN vd., 2008</text></g>
 <g id="kp"><text x="-20" y="-120" font-size="30" text-anchor="middle" fill="#ff5a1f">KEYİF BÖLGESİ</text><path d="M-10 -108 L4 -50" stroke="#ff5a1f" stroke-width="5" stroke-linecap="round" fill="none"/></g>
 ''' + box('kd', 560, 112, '#e02424', 'KANDIRILMADIN', 56, '#FFF8EB', INK, -6) + r'''
 <g id="eq"><g filter="url(#ps)"><rect x="-330" y="-70" width="660" height="140" rx="18" fill="#FFF8EB" stroke="#1c1b18" stroke-width="6"/></g>
   <text y="18" font-size="50" text-anchor="middle" fill="#1c1b18">TAT = ŞARAP + <tspan fill="#ff5a1f">FİYAT</tspan></text></g>
 ''' + TAGS + ELEMAN + r'''
 <g id="cnt"><g filter="url(#ps)"><rect x="100" y="1040" width="740" height="230" fill="#C9A27A" stroke="#1c1b18" stroke-width="6"/></g>
   <rect x="86" y="1026" width="768" height="30" rx="6" fill="#8B5E3C" stroke="#1c1b18" stroke-width="6"/>
   <path d="M150 1110 H790 M150 1180 H790" stroke="#a9825c" stroke-width="5"/></g>
 <g id="bots">''' + bott('bt1', 150, '#e02424', 1) + bott('bt2', 245, '#d4a017', 2) + bott('bt3', 340, '#5f8a4f', 3) + bott('bt4', 600, '#e02424', 4) + bott('bt5', 695, '#d4a017', 5) + r'''
   <g id="arcs" fill="none" stroke="#ff5a1f" stroke-width="6" stroke-dasharray="14 10" stroke-linecap="round"><path id="ar1" d="M150 880 Q375 640 600 880"/><path id="ar2" d="M245 880 Q470 700 695 880"/></g></g>
 ''' + box('st3', 420, 100, '#1c1b18', '5 DEĞİL, 3!', 50, '#E8B65C', None, -5)
     + cglass('cg1', 202, '$10', '#FFF8EB', INK) + cglass('cg2', 738, '$90', '#E8B65C', INK) + r'''
 <path id="str" d="" fill="none" stroke="''' + WINE + r'''" stroke-width="8" stroke-linecap="round"/>
 ''' + stars('sr1') + stars('sr2') + r'''
 <g id="wal"><g filter="url(#ps)"><rect x="-110" y="-70" width="220" height="140" rx="18" fill="#7a4b2a" stroke="#1c1b18" stroke-width="6"/></g>
   <path d="M-110 -20 H110" stroke="#1c1b18" stroke-width="5"/><rect x="40" y="-14" width="70" height="44" rx="10" fill="#5c361d" stroke="#1c1b18" stroke-width="5"/><circle cx="70" cy="8" r="8" fill="#E8B65C"/>
   <g id="coins"><circle id="cn1" r="22" fill="#E8B65C" stroke="#1c1b18" stroke-width="4"/><circle id="cn2" r="22" fill="#E8B65C" stroke="#1c1b18" stroke-width="4"/><circle id="cn3" r="22" fill="#E8B65C" stroke="#1c1b18" stroke-width="4"/></g>
   <g id="p80" transform="translate(0 -150) rotate(-5)"><g filter="url(#ps)"><rect x="-120" y="-46" width="240" height="92" fill="#1c1b18"/></g><text y="18" font-size="52" text-anchor="middle" fill="#E8B65C">+$80</text></g></g>
''' + yrn(r'''<g transform="translate(0 -20)"><path d="M-70 -80 h140 v20 h-10 v120 q0 30 -30 30 h-60 q-30 0 -30 -30 v-120 h-10z" fill="#b9d0ea" fill-opacity=".5" stroke="#FFF8EB" stroke-width="5"/>
   <rect x="-40" y="-90" width="80" height="14" fill="#FFF8EB"/><circle cx="-20" cy="60" r="18" fill="#E8B65C"/><circle cx="18" cy="50" r="18" fill="#E8B65C"/><circle cx="0" cy="25" r="18" fill="#E8B65C"/>
   <text y="0" font-size="24" text-anchor="middle" fill="#1c1b18">BAĞIŞ</text></g>
   <text y="150" font-size="32" text-anchor="middle" fill="#FFF8EB">"Üstünü bağışlar</text><text y="194" font-size="32" text-anchor="middle" fill="#ff5a1f">mısınız?"</text>'''))

SCENE = r'''
const B=__B__; const END=B.END; const SUBS=__SUBS__;
window.V={sfx:[[0.02,'thud'],[B.etk+.1,'pop'],[B.etk+1.6,'pop'],[B.sence+.1,'pop'],[B.kal+.1,'whoosh'],[B.kal+.9,'ticks'],[B.soz+.1,'whoosh'],[B.bes+.1,'whoosh'],
 [B.uc+.5,'thud'],[B.ayni+.8,'ticks'],[B.ayni+2.8,'ticks'],[B.sonuc+.3,'pop'],[B.sonuc+1.2,'pop'],[B.beyin+.1,'whoosh'],[B.keyif+.8,'ticks'],[B.kand,'thud'],
 [B.zevk+.2,'pop'],[B.parca+.1,'whoosh'],[B.alici+.1,'whoosh'],[B.tat+.4,'pop'],[B.tat+2,'pop'],[B.cep+1.4,'ticks'],[B.cep+2.4,'thud'],[B.yarin+.1,'whoosh'],[B.takip+.1,'pop']]};
const LINES=[[B.etk,B.kal-.1,'Aynı şarap,<br><span class="o">iki etiket.</span>'],[B.kal,B.bes-.1,'2008,<br><span class="o">20 kişi.</span>'],
 [B.bes,B.ayni-.1,'5 şarap dediler,<br><span class="o">3 tane vardı.</span>'],[B.ayni,B.sonuc-.1,'$10 mu,<br><span class="o">$90 mı?</span>'],
 [B.sonuc,B.beyin-.1,'Pahalı olan<br><span class="o">daha lezzetli.</span>'],[B.beyin,B.zevk-.1,'Beyin de<br><span class="o">inandı.</span>'],
 [B.zevk,B.alici-.1,'Fiyat,<br><span class="o">tadın parçası.</span>'],[B.alici,B.cep-.1,'<span class="o">Alıcıysan:</span><br>önce kör tat.'],
 [B.cep,B.yarin-.1,'Fark yoksa,<br><span class="o">para cepte.</span>'],
 [B.yarin,B.takip-.1,'Yarın<br><span class="o">Kasa Önü\'nde:</span>'],[B.takip,END,'Hoşuna gittiyse<br><span class="o">takip et.</span>']];
const BIG=[[B.sonuc,B.beyin]], HITS=[0.02,B.uc+.5,B.kand];
const MO={smile:['M-30 34 Q0 60 30 34','none'],big:['M-36 28 Q0 80 36 28 Z','#1c1b18'],o:['M-14 44 a14 17 0 1 0 28 0 a14 17 0 1 0 -28 0','#1c1b18'],
 flat:['M-24 44 H24','none'],smug:['M-28 44 Q8 54 32 30','none']};
const K=[[0,470,1],[B.kal,150,.62],[B.bes,470,.95],[B.beyin,150,.62],[B.zevk,470,1],[B.cep,300,1]];
const CG=[202,738], FL=1262;
function eman(t){
  __HEAD__
  let x=K[0][1],s=K[0][2];
  for(let i=1;i<K.length;i++){const [a,nx,ns]=K[i]; if(t>a){const k=io(p(t,a,.55)); x=L(K[i-1][1],nx,k); s=L(K[i-1][2],ns,k);}}
  s*=1-io(p(t,B.yarin,.35));
  let aL=8,aR=-8,phL=0,phR=0,tlL=0,tlR=0,m='smile',bw=0,lx=0,ly=0,wink=0,shut=0,blush=0,big=1,gL=0,gR=0,bL=0,bR=0,tagL='$10',tagR='$90',tv=0;
  if(t<B.kal){const k=io(p(t,.05,.35))*(1-io(p(t,B.kal-.2,.3))); aL=L(8,55,k); aR=L(-8,-55,k); gL=gR=t<B.kal-.05?1:0; tv=t>B.etk?ob(p(t,B.etk,.35)):0;
    if(t>B.etk){lx=t<B.etk+1.5?-7:7}
    if(t>B.sence){m='flat'; bw=8; lx=Math.sin(t*4)*7}}
  else if(t<B.bes){lx=7; m='smile'}
  else if(t<B.ayni){ if(t<B.uc){const k=io(p(t,B.bes+.5,.4)); aR=L(-8,-80,k)+Math.sin(t*5)*5*k; m='smile'} else {wink=1; m='smug'; bw=-3}}
  else if(t<B.sonuc){ m='smug';
    const k1=io(p(t,B.ayni+.15,.5))*(1-io(p(t,B.ayni+1.75,.35))); aL=L(8,150,k1); phL=L(0,-100,io(p(t,B.ayni+.45,.35))*(1-io(p(t,B.ayni+1.55,.3)))); bL=t<B.ayni+2.0?1:0;
    const k2=io(p(t,B.ayni+2.05,.5))*(1-io(p(t,B.ayni+3.65,.3))); aR=L(-8,-150,k2); phR=L(0,100,io(p(t,B.ayni+2.35,.35))*(1-io(p(t,B.ayni+3.45,.3)))); bR=(t>=B.ayni+2.0&&t<B.ayni+3.95)?1:0;
    lx=t<B.ayni+2?-7:7; ly=4}
  else if(t<B.beyin){m='o'; big=1.15; bw=10; lx=Math.sin(t*3)*6}
  else if(t<B.zevk){lx=8; ly=-4; m=t>B.kand?'smile':'o'; bw=t<B.kand?8:0}
  else if(t<B.alici){gR=1; tv=1; tagR='$90'; const k=io(p(t,B.zevk+.1,.4)); aR=L(-8,-40,k);
    if(t<B.parca){blush=k; shut=1; m='big'} else {blush=1-io(p(t,B.parca,.4)); m='smile'; ly=-6}}
  else if(t<B.cep){gL=gR=1; tv=1; tagL=tagR='?'; const k0=io(p(t,B.alici,.35)); aL=L(8,55,k0); aR=L(-40,-55,k0); m='smile';
    const k1=io(p(t,B.tat+.3,.45))*(1-io(p(t,B.tat+1.4,.4))); aL=L(aL,150,k1); tlL=30*k1;
    const k2=io(p(t,B.tat+1.9,.45))*(1-io(p(t,B.tat+3.0,.4))); aR=L(aR,-150,k2); tlR=-30*k2;
    if(k1>.5||k2>.5){shut=1; m='smug'} if(t>B.tat+3.2){m='flat'; bw=8}}
  else { const k=io(p(t,B.cep,.4)); const sh=1-io(p(t,B.cep+1.3,.4));
    aL=L(8,75,k*sh); aR=L(-8,-75,k*sh); m=t<B.cep+1.3?'flat':'big'; bw=t<B.cep+1.3?10:0; lx=t>B.cep+1.3?8:0;
    if(t>B.cep+1.3){aR=L(-8,-130,io(p(t,B.cep+1.5,.4))); blush=.6}}
  // render
  const bob=Math.sin(t*2.4)*3;
  tr('elm',`translate(${x} ${FL+bob}) scale(${s})`);
  tr('eHead',`translate(0 -385) rotate(${Math.sin(t*1.7)*2.5})`);
  tr('aL',`translate(-80 -280) rotate(${aL})`); tr('aR',`translate(80 -280) rotate(${aR})`);
  tr('hL',`translate(0 128) rotate(${-aL+phL+tlL})`); tr('hR',`translate(0 128) rotate(${-aR+phR+tlR})`);
  op('gL',gL); op('gR',gR); op('bL',bL); op('bR',bR);
  tr('gLt',`translate(-62 -8) rotate(6) scale(${tv})`); tr('gRt',`translate(62 -8) rotate(-6) scale(${tv})`);
  $('gLtt').textContent=tagL; $('gRtt').textContent=tagR;
  $('gRtb').setAttribute('fill',tagR==='$90'?'#E8B65C':'#FFF8EB');
  const bl=(t%3.3<.13)?.1:1;
  const ey=shut?.08:bl*big, eyR=wink?.08:ey;
  tr('eL',`translate(-32 -4) scale(${big} ${ey}) translate(32 4)`); tr('eR',`translate(32 -4) scale(${big} ${eyR}) translate(-32 4)`);
  tr('pL',`translate(${lx} ${ly})`); tr('pR',`translate(${lx} ${ly})`);
  tr('brw',`translate(0 ${-bw})`);
  $('mth').setAttribute('d',MO[m][0]); $('mth').setAttribute('fill',MO[m][1]);
  op('ckL',blush); op('ckR',blush);
  tr('qm',`translate(110 -570) rotate(${Math.sin(t*5)*8}) scale(${W(B.sence,B.kal)})`);
  const spv=W(B.zevk+.2,B.parca+.3); [['sp1',-120,-480],['sp2',125,-500],['sp3',112,-380]].forEach(([id,a,b],i)=>tr(id,`translate(${a} ${b}) rotate(${t*90+i*30}) scale(${spv*(.8+.3*Math.sin(t*6+i))})`));
  // pour stream
  let sd='';
  [[aL,phL,-1,0,B.ayni+.75,B.ayni+1.6],[aR,phR,1,1,B.ayni+2.7,B.ayni+3.45]].forEach(([a,ph,sg,gi,t0,t1])=>{
    if(t>t0&&t<t1&&t>B.ayni&&t<B.sonuc){const Sx=x+sg*80*s, Sy=FL-280*s, A=a*R, P=ph*R;
      const hx=Sx-128*s*Math.sin(A), hy=Sy+128*s*Math.cos(A); const tx=hx+140*s*Math.sin(P), ty=hy-140*s*Math.cos(P);
      const gx=CG[gi], gy=1040-.85*(52+70*.8*p(t,t0,t1-t0));
      sd=`M${tx} ${ty} Q${tx} ${(ty+gy)/2} ${gx} ${gy}`}});
  $('str').setAttribute('d',sd);
}
function scene(t){
  __HEAD__
  eman(t);
  const pl=t>B.soz+.4&&t<B.alici; tr('pill',`translate(470 92) scale(${pl?ob(p(t,B.soz+.4,.4))*(1-io(p(t,B.alici-.3,.3))):0})`);
  // kaliforniya
  const kv=W(B.kal,B.bes+.1); tr('kc',`translate(560 600) scale(${kv*.92})`);
  tr('ppl',`translate(560 920) scale(${kv})`);
  for(let i=0;i<20;i++) tr('pp'+i,`translate(${-160+(i%5)*80} ${-120+Math.floor(i/5)*80}) scale(${ob(p(t,B.kal+.8+i*.07,.3))})`);
  // tezgah
  const cv=t>B.bes&&t<B.beyin+.4?io(p(t,B.bes,.45))*(1-io(p(t,B.beyin,.4))):0;
  tr('cnt',`translate(0 ${(1-cv)*420})`); op('cnt',cv>0.01?1:0); tr('tagS','scale(0)');
  const bv=W(B.bes,B.ayni+.15);
  for(let i=1;i<=5;i++){const xx=[0,150,245,340,600,695][i]; tr('bt'+i,`translate(${xx} ${1040+(1-cv)*420}) scale(${t>B.bes+.3+i*.12?bv*ob(p(t,B.bes+.3+i*.12,.3)):0})`)}
  const ak=io(p(t,B.uc+.2,.5)); op('arcs',t>B.uc&&t<B.ayni?1:0); $('ar1').style.strokeDashoffset=(1-ak)*400; $('ar2').style.strokeDashoffset=(1-ak)*400;
  $('ar1').style.opacity=ak; $('ar2').style.opacity=io(p(t,B.uc+.45,.4));
  tr('st3',`translate(470 720) rotate(-5) scale(${t>B.uc+.5?W(B.uc,B.ayni+.1)*L(1.7,1,io(p(t,B.uc+.5,.15))):0})`);
  // bardaklar
  const gv=t>B.ayni&&t<B.beyin+.3?ob(p(t,B.ayni+.1,.35))*(1-io(p(t,B.beyin,.3))):0;
  tr('cg1',`translate(202 ${1040}) scale(${.85*gv})`); tr('cg2',`translate(738 1040) scale(${.85*gv})`);
  const l1=.8*p(t,B.ayni+.75,.85), l2=.8*p(t,B.ayni+2.7,.75);
  [['cg1w',l1],['cg2w',l2]].forEach(([id,l])=>{$(id).setAttribute('y',-52-70*l);$(id).setAttribute('height',70*l+2)});
  tr('cg1t',`translate(52 -30) rotate(8) scale(${ob(p(t,B.ayni+1.2,.3))})`); tr('cg2t',`translate(52 -30) rotate(8) scale(${ob(p(t,B.ayni+3.1,.3))})`);
  // yıldızlar
  const sv=W(B.sonuc,B.beyin+.1); tr('sr1',`translate(215 800) scale(${sv*1.45})`); tr('sr2',`translate(725 800) scale(${sv*1.45})`);
  for(let i=0;i<5;i++){ $('sr1_'+i).setAttribute('fill',(i<2&&t>B.sonuc+.3+i*.15)?'#8c8880':'#e8e3d6');
    $('sr2_'+i).setAttribute('fill',(i<4&&t>B.sonuc+1.0+i*.15)?'#ff5a1f':'#e8e3d6');
    tr('sr2_'+i,`scale(${(i<4&&t>B.sonuc+1.0+i*.15)?L(1.5,1,io(p(t,B.sonuc+1.0+i*.15,.15))):1})`)}
  // beyin
  const brv=W(B.beyin,B.zevk+.1);
  tr('br1',`translate(400 760) scale(${t>B.beyin+.2?brv*ob(p(t,B.beyin+.2,.35))*.9:0})`); tr('br2',`translate(720 760) scale(${t>B.beyin+.5?brv*ob(p(t,B.beyin+.5,.35))*.9:0})`);
  tr('fmri',`translate(560 1000) scale(${brv})`);
  const g1=.25*io(p(t,B.keyif+.6,.6)), g2=io(p(t,B.keyif+.9,.8))*(.75+.2*Math.sin(t*7));
  op('br1g',g1); op('br2g',g2); tr('br1g',`scale(${.6+g1})`); tr('br2g',`scale(${.7+.5*io(p(t,B.keyif+.9,.8))})`);
  tr('kp',`translate(720 760) scale(${t>B.keyif+1.2?W(B.keyif+1.2,B.kand+.1):0})`);
  tr('kd',`translate(560 780) rotate(-6) scale(${t>B.kand?W(B.kand,B.zevk+.1)*L(1.8,1,io(p(t,B.kand,.15))):0})`);
  // denklem
  tr('eq',`translate(470 640) scale(${W(B.parca,B.alici+.1)})`);
  // alıcı
  tr('tagA',`translate(470 560) scale(${W(B.alici,B.tat+.1)})`);
  // cüzdan
  const wv=W(B.cep+1.2,B.yarin+.15); tr('wal',`translate(700 1010) scale(${wv})`);
  [['cn1',0],['cn2',.25],['cn3',.5]].forEach(([id,d])=>{const k=p(t,B.cep+1.5+d,.45); $(id).setAttribute('cx',(d*80-20)); $(id).setAttribute('cy',L(-260,-30,k*k)); op(id,k>0&&k<1?1:0)});
  tr('p80',`translate(0 -150) rotate(-5) scale(${t>B.cep+2.4?L(1.8,1,io(p(t,B.cep+2.4,.15))):0})`);
  __TAIL__
}
'''.replace('__HEAD__', JS_HEAD).replace('__TAIL__', JS_TAIL)
make(out, B, segs, REPL, 'TAKTİK · 31', 'FİŞ 0027', 'FİYAT ETKİSİ', 'Aynı şarap,', 'farklı tat?', SVG, SCENE)
