# Bilim adamı (ana karakter): tek parça doku, iskelet ağırlıklı örgü (WebGL), el/ağız/göz katmanları SVG.
# Dinlenme koordinatları: T-pozu görseli (896x1200). Ayak ortası (450,1188).
import json
from spr import uri
B = '/home/claude/karakter/bil/'
MESH = json.load(open(B + 'orgu.json'))
HANDS = json.load(open(B + 'eller.json'))
INK = '#1a1614'
PIV = {'root': (450, 1000), 'neck': (450, 398), 'shL': (335, 478), 'elL': (225, 478), 'wrL': (116, 478),
       'shR': (565, 478), 'elR': (675, 478), 'wrR': (784, 478), 'foot': (450, 1188)}
EYES = [(382, 258, 31, 8.5, 15), (515, 258, 31, 8.5, -13)]
MOUTH = (451, 332, .82)
HS = .44

def _hands(id, s):
    out = ''
    for n, m in HANDS.items():
        bx, by, bw, bh = m['box']; ox, oy = m['o2']
        mir = ' scale(-1 1)' if (s == 'R') == (n in ('rest', 'palm', 'wave')) else ''
        out += (f'<g id="{id}_h{s}_{n}" style="display:none"><g transform="scale({HS}){mir} rotate({m["rot"]}) translate({-ox} {-oy})">'
                f'<image href="{uri("bil_el_" + n)}" x="{bx}" y="{by}" width="{bw}" height="{bh}"/></g></g>')
    return out

def overlay(id):
    """SVG katmanı (kafa: göz+ağız, eller). Kanvasın tam üstüne aynı koordinatla konur."""
    ink = INK; mx, my, ms = MOUTH
    mouths = (
        f'<path id="{id}_m0" d="M-44 -6 Q-6 22 42 -10" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
        f'<g id="{id}_m1"><path d="M-30 -6 Q-2 28 30 -6 Q0 2 -30 -6Z" fill="#5a1d14" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/></g>'
        f'<g id="{id}_m2"><path d="M-38 -8 Q-2 46 38 -8 Q0 0 -38 -8Z" fill="#5a1d14"/><ellipse cx="0" cy="20" rx="16" ry="7" fill="#e5807a"/>'
        f'<path d="M-38 -8 Q-2 46 38 -8 Q0 0 -38 -8Z" fill="none" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/></g>'
        f'<g id="{id}_m3"><path d="M-42 -10 Q-2 62 42 -10 Q0 -2 -42 -10Z" fill="#5a1d14"/><ellipse cx="0" cy="30" rx="19" ry="9" fill="#e5807a"/>'
        f'<path d="M-36 -8 Q0 -2 36 -8 L33 2 Q0 8 -33 2Z" fill="#fff"/>'
        f'<path d="M-42 -10 Q-2 62 42 -10 Q0 -2 -42 -10Z" fill="none" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/></g>'
        f'<path id="{id}_m4" d="M-50 -8 Q-6 38 48 -14" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
        f'<g id="{id}_m5"><ellipse cx="0" cy="10" rx="15" ry="19" fill="#5a1d14" stroke="{ink}" stroke-width="7"/></g>')
    eyes = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/><circle id="{id}_p{i}" cx="{x+dx}" cy="{y}" r="{pr}" fill="{ink}"/>'
                   f'<g id="{id}_l{i}" style="display:none"><circle cx="{x}" cy="{y}" r="{r+2}" fill="#f2c4a0"/>'
                   f'<path d="M{x-r+4} {y+2} Q{x} {y+13} {x+r-4} {y+2}" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/></g>'
                   for i, (x, y, r, pr, dx) in enumerate(EYES))
    hd = f'<g id="{id}_ohd">{eyes}<g transform="translate({mx} {my}) scale({ms})">{mouths}</g></g>'
    hands = ''.join(f'<g id="{id}_o{s}"><g transform="translate({PIV["wr"+s][0]} {PIV["wr"+s][1]})"><g id="{id}_w{s}">{_hands(id, s)}</g></g></g>' for s in 'LR')
    return f'<g id="{id}_ov">{hd}{hands}</g>'

GEST = {  # [omuz, dirsek, bilek, el]  (L kolu -x, R kolu +x yönünde T-pozu)
    'rest':   {'L': [-72, -4, 0, 'rest'], 'R': [72, 4, 0, 'rest']},
    'anlat':  {'L': [-55, 95, -10, 'palm'], 'R': [72, 4, 0, 'rest']},
    'acik':   {'L': [-38, 78, -5, 'palm'], 'R': [38, -78, 5, 'palm']},
    'goster': {'L': [-72, -4, 0, 'rest'], 'R': [-10, -6, 0, 'point']},
    'gosterL':{'L': [10, 6, 0, 'point'], 'R': [72, 4, 0, 'rest']},
    'bas':    {'L': [-72, -4, 0, 'rest'], 'R': [68, -92, 0, 'thumb']},
    'salla':  {'L': [-72, -4, 0, 'rest'], 'R': [-20, -62, 0, 'wave']},
    'yumruk': {'L': [-72, -4, 0, 'rest'], 'R': [64, -128, 0, 'fist']},
    'dusun':  {'L': [-72, -4, 0, 'rest'], 'R': [60, -150, 10, 'fist']},
}

JS = r'''
const SK_MESH=__MESH__, SK_PIV=__PIV__, SK_GEST=__GEST__;
const SK={};
function skInit(id,canvas,texUri){
  const gl=canvas.getContext('webgl2',{premultipliedAlpha:true,alpha:true,antialias:true,preserveDrawingBuffer:true});
  const vs=`#version 300 es
  in vec2 p; in vec2 bi; in vec2 bw; uniform mat3 Bn[6]; uniform mat3 Wm; uniform vec2 tx; uniform vec2 vp; out vec2 uv;
  void main(){ vec3 q=(Bn[int(bi.x)]*vec3(p,1.))*bw.x+(Bn[int(bi.y)]*vec3(p,1.))*bw.y; vec3 s=Wm*vec3(q.xy,1.);
    gl_Position=vec4(s.x/vp.x*2.-1.,1.-s.y/vp.y*2.,0.,1.); uv=p/tx; }`;
  const fs=`#version 300 es
  precision highp float; in vec2 uv; uniform sampler2D T; out vec4 o; void main(){ o=texture(T,uv); }`;
  const sh=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))console.log(gl.getShaderInfoLog(x));return x};
  const pr=gl.createProgram(); gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs)); gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs)); gl.linkProgram(pr); gl.useProgram(pr);
  const V=SK_MESH.v, n=V.length, buf=new Float32Array(n*6);
  V.forEach((v,i)=>buf.set(v,i*6));
  const vb=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,vb); gl.bufferData(gl.ARRAY_BUFFER,buf,gl.STATIC_DRAW);
  [['p',0],['bi',2],['bw',4]].forEach(([nm,off])=>{const l=gl.getAttribLocation(pr,nm); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l,2,gl.FLOAT,false,24,off*4)});
  const ib=gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint32Array(SK_MESH.tri),gl.STATIC_DRAW);
  const tex=gl.createTexture(); const img=new Image();
  SK[id]={gl,pr,ready:false,count:SK_MESH.tri.length,canvas};
  img.onload=()=>{gl.bindTexture(gl.TEXTURE_2D,tex); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,img); gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    SK[id].ready=true; window.SK_READY=(window.SK_READY||0)+1};
  img.src=texUri;
  gl.enable(gl.BLEND); gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
  gl.uniform2f(gl.getUniformLocation(pr,'tx'),SK_MESH.W,SK_MESH.H); gl.uniform2f(gl.getUniformLocation(pr,'vp'),canvas.width,canvas.height);
}
// 2B afin: [a,b,c,d,e,f]  x'=a x+c y+e, y'=b x+d y+f
const AM=(m,n)=>[m[0]*n[0]+m[2]*n[1], m[1]*n[0]+m[3]*n[1], m[0]*n[2]+m[2]*n[3], m[1]*n[2]+m[3]*n[3], m[0]*n[4]+m[2]*n[5]+m[4], m[1]*n[4]+m[3]*n[5]+m[5]];
const AR=(deg,[px,py])=>{const r=deg*Math.PI/180,c=Math.cos(r),s=Math.sin(r);return [c,s,-s,c,px-c*px+s*py,py-s*px-c*py]};
const AT=(x,y)=>[1,0,0,1,x,y], AS=(sx,sy)=>[sx,0,0,sy,0,0];
const m3=m=>[m[0],m[1],0,m[2],m[3],0,m[4],m[5],1];
const sm5=x=>x<=0?0:x>=1?1:x*x*x*(x*(x*6-15)+10);
function skPose(t,g){
  // jestler arası yumuşak geçiş; omuz önde, dirsek ve el gecikmeli
  let cur=g[0][1],prev=cur,t0=-9; for(const [tt,n] of g){ if(t>=tt){prev=cur;cur=n;t0=tt} }
  const A=SK_GEST[prev]||SK_GEST.rest, Bq=SK_GEST[cur]||SK_GEST.rest;
  const k=j=>{const x=(t-t0-j*.06)/.55; return sm5(x)+Math.sin(Math.PI*Math.min(1,Math.max(0,x)))*.04};
  const o={cur}; ['L','R'].forEach(s=>{o[s]=[0,1,2].map(j=>A[s][j]+(Bq[s][j]-A[s][j])*k(j)); o[s+'h']=(k(2)<.5?A:Bq)[s][3]}); return o;
}
function SKIN(id,t,o){
  const d=Object.assign({x:540,y:1500,s:1,g:[[0,'rest']],talk:1,look:[0,0],exp:'',show:1},o);
  const S=SK[id]; const ov=document.getElementById(id+'_ov');
  S.canvas.style.display=d.show?'':'none'; ov.style.display=d.show?'':'none'; if(!d.show) return;
  const i=Math.floor(t*30), env=(typeof ENV!=='undefined'&&i>=0&&i<ENV.length)?ENV[i]:0;
  const P=skPose(t,d.g);
  const Wm=AM(AT(d.x,d.y),AM(AS(d.s,d.s),AT(-SK_PIV.foot[0],-SK_PIV.foot[1])));
  const root=AR(Math.sin(t*.9)*.7+env*.6,SK_PIV.root);
  const head=AM(root,AR(env*2.2+Math.sin(t*1.3)*1.4,SK_PIV.neck));
  const idle=(s)=>Math.sin(t*1.7+(s==='L'?0:2.1))*1.3;
  const beat=(P.cur==='anlat'||P.cur==='acik')?env*6:0;
  const uL=AM(root,AR(P.L[0]+(P.Lh==='rest'?idle('L'):0),SK_PIV.shL)), fL=AM(uL,AR(P.L[1]+beat,SK_PIV.elL));
  const uR=AM(root,AR(P.R[0]-(P.Rh==='rest'?idle('R'):0),SK_PIV.shR)), fR=AM(uR,AR(P.R[1]-(P.cur==='acik'?beat:0),SK_PIV.elR));
  const B=[root,head,uL,fL,uR,fR];
  if(S.ready){const gl=S.gl; gl.viewport(0,0,S.canvas.width,S.canvas.height); gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.uniformMatrix3fv(gl.getUniformLocation(S.pr,'Bn'),false,new Float32Array(B.flatMap(m3)));
    gl.uniformMatrix3fv(gl.getUniformLocation(S.pr,'Wm'),false,new Float32Array(m3(Wm)));
    gl.drawElements(gl.TRIANGLES,S.count,gl.UNSIGNED_INT,0);}
  const mt=m=>`matrix(${m.join(' ')})`, $$=k=>document.getElementById(id+k);
  $$('_ohd').setAttribute('transform',mt(AM(Wm,head)));
  $$('_oL').setAttribute('transform',mt(AM(Wm,fL))); $$('_oR').setAttribute('transform',mt(AM(Wm,fR)));
  $$('_wL').setAttribute('transform',`rotate(${90+P.L[2]+Math.sin(t*2.3)*2})`); $$('_wR').setAttribute('transform',`rotate(${-90+P.R[2]-Math.sin(t*2.1)*2})`);
  ['L','R'].forEach(s=>['point','palm','thumb','fist','rest','wave'].forEach(n=>{$$('_h'+s+'_'+n).style.display=(n===P[s+'h'])?'':'none'}));
  [[382,15],[515,-13]].forEach(([x,dx],q)=>{const pe=$$('_p'+q); pe.setAttribute('cx',x+dx+d.look[0]); pe.setAttribute('cy',258+d.look[1])});
  let m=(d.talk&&typeof MOUTH!=='undefined'&&i>=0&&i<MOUTH.length)?MOUTH[i]:0;
  if(d.exp==='gul'&&m===0) m=4; if(d.exp==='sas'&&m===0) m=5;
  for(let q=0;q<6;q++) $$('_m'+q).style.display=(q===m)?'':'none';
  const bl=((t+.7)%3.9)<.12; [0,1].forEach(q=>{$$('_l'+q).style.display=bl?'':'none'});
}
'''
JS = (JS.replace('__MESH__', json.dumps(MESH, separators=(',', ':')))
        .replace('__PIV__', json.dumps(PIV)).replace('__GEST__', json.dumps(GEST)))
TEX = lambda: uri('bil_doku')
