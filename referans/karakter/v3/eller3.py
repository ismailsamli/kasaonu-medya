import cv2, numpy as np, json, math, sys
from kes3 import load_cut
OUT='/home/claude/uret/spr/'
src, P = sys.argv[1], sys.argv[2]
im,a=load_cut(src)
HANDS={'point':((60,115,480,345),(80,252),(1,0)),'palm':((510,40,840,465),(650,446),(0,-1)),
       'thumb':((65,400,410,740),(82,645),(1,0)),'fist':((510,495,820,735),(524,645),(1,0)),
       'rest':((55,850,400,1095),(72,948),(1,.2)),'wave':((505,795,830,1185),(735,1162),(-.45,-1))}
meta={}
for n,((x0,y0,x1,y1),(ox,oy),(vx,vy)) in HANDS.items():
    out=np.dstack([im,a])[y0:y1,x0:x1].copy()
    cv2.imwrite(f'{P}_el_{n}.png',out); cv2.imwrite(OUT+f'{P}_el_{n}.webp',out,[cv2.IMWRITE_WEBP_QUALITY,95])
    rot=math.degrees(math.atan2(1,0)-math.atan2(vy,vx))
    meta[n]={'box':[x0,y0,x1-x0,y1-y0],'o':[ox,oy],'rot':round(rot,1)}
json.dump(meta,open(f'eller_{P}.json','w'),indent=0); print(meta)
