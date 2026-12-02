import json, sys
from kit import make, box, yrn, JS_HEAD, JS_TAIL
from spr import sprite, CLIPS, envelope, JS as SJS, host, mouth_track, JS_HOST
B = json.loads(sys.argv[1]); out = sys.argv[2]
segs = json.load(open('/home/claude/uret/metin/demo_segs.json'))
REPL = [("on dolar", "$10"), ("doksan dolar", "$90"), ("İki bin sekizde", "2008'de"), ("yirmi kişiye", "20 kişiye")]
B['start'] = B['etk']
ENV = envelope('/home/claude/ses/demo_in.wav'); MOUTH = mouth_track(ENV)
INK = '#1a1614'; WINE = '#8e1b3a'

def glass(id, tag, tagfill):
    return (f'<g id="{id}"><g filter="url(#ps)"><path d="M-46 -170 Q-52 -78 0 -64 Q52 -78 46 -170 Z" fill="#fbf8f1" stroke="{INK}" stroke-width="7"/></g>'
            f'<path d="M-42 -128 Q-42 -76 0 -70 Q42 -76 42 -128 Z" fill="{WINE}"/><path d="M-30 -150 q-6 30 4 52" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M-46 -170 Q-52 -78 0 -64 Q52 -78 46 -170 Z" fill="none" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M0 -64 V-6" stroke="{INK}" stroke-width="9"/><path d="M-34 -4 H34" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
            f'<g id="{id}t"><path d="M-6 -40 L-30 -64" stroke="{INK}" stroke-width="4"/><rect x="-60" y="-62" width="120" height="64" rx="10" fill="{tagfill}" stroke="{INK}" stroke-width="5"/>'
            f'<text y="-18" font-size="40" text-anchor="middle" fill="{INK}">{tag}</text></g></g>')

SVG = (CLIPS + r'''
 <g id="pill" transform="translate(470 92)"><rect x="-300" y="-26" width="600" height="52" rx="26" fill="#1c1b18"/><text y="10" font-size="24" text-anchor="middle" fill="#FFF8EB">SONDA: TUZAKTAN ÇIKIŞ ↓</text></g>
 <g id="kc"><g filter="url(#ps)"><rect x="-280" y="-80" width="560" height="160" rx="10" fill="#243139"/></g><text y="-8" font-size="46" text-anchor="middle" fill="#E8B65C">KALİFORNİYA · 2008</text>
   <text y="48" font-size="30" text-anchor="middle" fill="#FFF8EB">20 KİŞİ · ŞARAP TADIMI</text></g>
 <g id="lab"><rect x="560" y="700" width="330" height="16" rx="4" fill="#8B5E3C" stroke="#1a1614" stroke-width="5"/>
   <path d="M600 700 v-60 h24 v60 M650 700 l-14 -50 h44 l-14 50 M720 700 v-80 a20 20 0 0 1 40 0 v80" fill="#d9f2ef" stroke="#1a1614" stroke-width="5"/>
   <rect x="602" y="660" width="20" height="40" fill="#4fd38a"/><rect x="722" y="650" width="36" height="50" fill="#e8a33c"/></g>
 <g id="spd" stroke="#1a1614" stroke-width="6" stroke-linecap="round" opacity=".5"><path d="M0 -300 h90 M20 -220 h120 M-10 -140 h80"/></g>
 ''' + glass('gl1', '$10', '#FFF8EB') + glass('gl2', '$90', '#E8B65C')
     + sprite('s2', 'tam_bil00', 660) + host('h1', 700)
     + r'''<g id="qm"><path d="M-70 -60 h140 a20 20 0 0 1 20 20 v70 a20 20 0 0 1 -20 20 h-90 l-40 34 l8 -34 h-18 a20 20 0 0 1 -20 -20 v-70 a20 20 0 0 1 20 -20z" fill="#FFF8EB" stroke="#1a1614" stroke-width="6"/><text y="26" font-size="78" text-anchor="middle" fill="#ff5a1f">?</text></g>
 <path d="M-40 1262 H980" stroke="#1c1b18" stroke-width="10" stroke-linecap="round"/>
''' + yrn(''))

SCENE = (r'''
const B=__B__; const END=B.END; const SUBS=__SUBS__; const ENV=__ENV__; const MOUTH=__MOUTH__;
window.V={sfx:[[0.02,'thud'],[B.etk+.1,'pop'],[B.etk+1.7,'pop'],[B.sence+.1,'whoosh'],[B.kal,'whoosh'],[B.kal+.55,'thud'],[B.soz+.1,'whoosh']]};
const LINES=[[B.etk,B.kal-.1,'Aynı şarap,<br><span class="o">iki etiket.</span>'],[B.kal,END,'2008,<br><span class="o">20 kişi.</span>']];
const BIG=[], HITS=[];
''' + SJS + JS_HOST + r'''
function scene(t){
  __HEAD__
  HOST('h1',t,{x:215});
  const gv=t<B.kal?1:1-io(p(t,B.kal,.3));
  tr('gl1',`translate(${L(1140,560,oc(p(t,.2,.45)))} 900) rotate(-5) scale(${gv})`);
  tr('gl2',`translate(${L(1300,790,oc(p(t,.35,.45)))} 900) rotate(5) scale(${gv})`);
  tr('gl1t',`scale(${t>B.etk+.2?ob(p(t,B.etk+.2,.3)):0})`); tr('gl2t',`scale(${t>B.etk+1.6?ob(p(t,B.etk+1.6,.3)):0})`);
  tr('qm',`translate(400 520) scale(${W(B.sence+.2,B.kal)})`);
  S('s2',t,{x:690,t0:B.kal+.3,t1:END,idle:0,env:0});
  op('lab',0); tr('spd','scale(0)');
  tr('kc',`translate(560 455) scale(${t>B.kal+.7?ob(p(t,B.kal+.7,.35))*.8:0})`);
  const pl=t>B.soz+.4; tr('pill',`translate(470 92) scale(${pl?ob(p(t,B.soz+.4,.4)):0})`);
  __TAIL__
}
''').replace('__HEAD__', JS_HEAD).replace('__TAIL__', JS_TAIL).replace('__ENV__', json.dumps(ENV)).replace('__MOUTH__', json.dumps(MOUTH))
make(out, B, segs, REPL, 'TAKTİK · 31', 'FİŞ 0027', 'FİYAT ETKİSİ', 'Aynı şarap,', 'farklı tat?', SVG, SCENE)
