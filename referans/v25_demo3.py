import json, sys
from kit import make, yrn, JS_HEAD, JS_TAIL
from spr import envelope, mouth_track, uri, size
from rig import rig, JS as RJS
B = json.loads(sys.argv[1]); out = sys.argv[2]
segs = json.load(open('/home/claude/uret/metin/demo_segs.json'))
REPL = [("on dolar", "$10"), ("doksan dolar", "$90"), ("İki bin sekizde", "2008'de"), ("yirmi kişiye", "20 kişiye")]
B['start'] = B['etk']
ENV = envelope('/home/claude/ses/demo_in.wav'); MOUTH = mouth_track(ENV)
INK = '#1a1614'; WINE = '#8e1b3a'

def glass(id, tag, tagfill):
    return (f'<g id="{id}"><ellipse cx="0" cy="-2" rx="40" ry="9" fill="#1c1b18" opacity=".15"/><g filter="url(#ps)"><path d="M-46 -170 Q-52 -78 0 -64 Q52 -78 46 -170 Z" fill="#fbf8f1" stroke="{INK}" stroke-width="7"/></g>'
            f'<path d="M-42 -128 Q-42 -76 0 -70 Q42 -76 42 -128 Z" fill="{WINE}"/><path d="M-30 -150 q-6 30 4 52" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M-46 -170 Q-52 -78 0 -64 Q52 -78 46 -170 Z" fill="none" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M0 -64 V-6" stroke="{INK}" stroke-width="9"/><path d="M-34 -4 H34" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
            f'<g id="{id}t"><path d="M-6 -40 L-30 -64" stroke="{INK}" stroke-width="4"/><rect x="-60" y="-62" width="120" height="64" rx="10" fill="{tagfill}" stroke="{INK}" stroke-width="5"/>'
            f'<text y="-18" font-size="40" text-anchor="middle" fill="{INK}">{tag}</text></g></g>')

bw, bh = size('bil_08'); BH = 380; BWd = bw * BH / bh
LAB = (f'<g id="lab"><defs><clipPath id="labc"><rect x="-210" y="-250" width="420" height="440" rx="22"/></clipPath></defs>'
       f'<g filter="url(#ps)"><rect x="-210" y="-250" width="420" height="440" rx="22" fill="#dff0ee" stroke="{INK}" stroke-width="7"/></g>'
       f'<g clip-path="url(#labc)"><rect x="-210" y="-120" width="420" height="14" fill="#8B5E3C"/>'
       f'<path d="M-170 -120 v-50 h20 v50 M-120 -120 l-12 -44 h38 l-12 44 M120 -120 v-70 a17 17 0 0 1 34 0 v70" fill="#f7fbfb" stroke="{INK}" stroke-width="5"/>'
       f'<rect x="-168" y="-150" width="16" height="30" fill="#4fd38a"/><rect x="122" y="-160" width="30" height="40" fill="#e8a33c"/>'
       f'<image href="{uri("bil_08")}" x="{-BWd/2:.0f}" y="{190-BH}" width="{BWd:.0f}" height="{BH}"/></g>'
       f'<rect x="-210" y="130" width="420" height="60" fill="#243139"/><text y="169" textLength="380" lengthAdjust="spacingAndGlyphs" font-size="27" text-anchor="middle" fill="#E8B65C">DENEY · KALİFORNİYA · 2008</text>'
       f'<rect x="-210" y="-250" width="420" height="440" rx="22" fill="none" stroke="{INK}" stroke-width="7"/></g>')

SVG = (r'''
 <g id="pill" transform="translate(470 92)"><rect x="-300" y="-26" width="600" height="52" rx="26" fill="#1c1b18"/><text y="10" font-size="24" text-anchor="middle" fill="#FFF8EB">SONDA: TUZAKTAN ÇIKIŞ ↓</text></g>
 ''' + LAB + glass('gl1', '$10', '#FFF8EB') + glass('gl2', '$90', '#E8B65C') + r'''
 <g id="ppl" transform="translate(650 1010)">''' + ''.join(f'<g transform="translate({-160+(i%10)*36} {(i//10)*44})"><circle cy="-14" r="9" fill="#243139"/><rect x="-10" y="-4" width="20" height="24" rx="8" fill="#243139"/></g>' for i in range(20)) + r'''</g>
 <g id="qm"><path d="M-70 -60 h140 a20 20 0 0 1 20 20 v70 a20 20 0 0 1 -20 20 h-90 l-40 34 l8 -34 h-18 a20 20 0 0 1 -20 -20 v-70 a20 20 0 0 1 20 -20z" fill="#FFF8EB" stroke="#1a1614" stroke-width="6"/><text y="26" font-size="78" text-anchor="middle" fill="#ff5a1f">?</text></g>
 ''' + rig('h1', 720) + r'''
 <path d="M-40 1262 H980" stroke="#1c1b18" stroke-width="10" stroke-linecap="round"/>
''' + yrn(''))

SCENE = (r'''
const B=__B__; const END=B.END; const SUBS=__SUBS__; const ENV=__ENV__; const MOUTH=__MOUTH__;
window.V={sfx:[[0.02,'thud'],[B.etk+.2,'pop'],[B.etk+1.6,'pop'],[B.sence+.2,'pop'],[B.kal+1.2,'whoosh'],[B.soz+.1,'whoosh']]};
const LINES=[[B.etk,B.kal-.1,'Aynı şarap,<br><span class="o">iki etiket.</span>'],[B.kal,END,'2008,<br><span class="o">20 kişi.</span>']];
const BIG=[], HITS=[];
''' + RJS + r'''
function scene(t){
  __HEAD__
  // sunucu: yürüyüş ve jestler
  const w=p(t,B.kal+.1,1.1); const walking=t>B.kal+.1&&t<B.kal+1.2;
  const x=L(300,190,io(w));
  RIG('h1',t,{x:x,face:walking?-1:1,walk:walking?1:0,
    g:[[0,'anlat'],[B.etk,'goster'],[B.sence,'acik'],[B.kal,'rest'],[B.kal+1.3,'goster'],[B.soz,'anlat'],[B.soz+2.4,'bas']]});
  // bardaklar
  const gv=t<B.kal?1:1-io(p(t,B.kal,.3));
  tr('gl1',`translate(${L(1140,600,oc(p(t,.2,.45)))} 1262) scale(${gv})`);
  tr('gl2',`translate(${L(1300,800,oc(p(t,.35,.45)))} 1262) scale(${gv})`);
  tr('gl1t',`scale(${t>B.etk+.2?ob(p(t,B.etk+.2,.3)):0})`); tr('gl2t',`scale(${t>B.etk+1.6?ob(p(t,B.etk+1.6,.3)):0})`);
  tr('qm',`translate(470 560) scale(${W(B.sence+.2,B.kal)})`);
  // deney kartı (bilim adamı sadece burada)
  tr('lab',`translate(650 700) scale(${t>B.kal+1.2?ob(p(t,B.kal+1.2,.4))*W(B.kal+1.2,END+1):0})`);
  tr('ppl',`translate(650 1010) scale(${t>B.kal+2.2?ob(p(t,B.kal+2.2,.35)):0})`);
  const pl=t>B.soz+.4; tr('pill',`translate(470 92) scale(${pl?ob(p(t,B.soz+.4,.4)):0})`);
  __TAIL__
}
''').replace('__HEAD__', JS_HEAD).replace('__TAIL__', JS_TAIL).replace('__ENV__', json.dumps(ENV)).replace('__MOUTH__', json.dumps(MOUTH))
make(out, B, segs, REPL, 'TAKTİK · 31', 'FİŞ 0027', 'FİYAT ETKİSİ', 'Aynı şarap,', 'farklı tat?', SVG, SCENE)
