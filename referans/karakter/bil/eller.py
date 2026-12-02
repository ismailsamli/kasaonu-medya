import cv2, numpy as np, json, math
from scipy import ndimage as ndi
im=cv2.imread('eller_bil.jpg'); near=im.min(2)>238
lab,n=ndi.label(near); border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
a=(~np.isin(lab,list(border))).astype(np.uint8)*255; a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(a,(3,3),0)
H={'point':((50,95,500,372),(66,250),(1,0)),'palm':((500,60,855,428),(522,372),(.62,-.78)),
   'thumb':((60,405,412,752),(72,640),(1,0)),'fist':((492,470,828,732),(502,620),(1,0)),
   'rest':((55,850,418,1112),(66,968),(1,.22)),'wave':((500,770,832,1178),(728,1158),(-.38,-1))}
meta={}
for n,((x0,y0,x1,y1),(ox,oy),(vx,vy)) in H.items():
    out=np.dstack([im,a])[y0:y1,x0:x1]
    cv2.imwrite(f'el_{n}.png',out); cv2.imwrite(f'/home/claude/uret/spr/bil_el_{n}.webp',out,[cv2.IMWRITE_WEBP_QUALITY,95])
    meta[n]={'box':[x0,y0,x1-x0,y1-y0],'o':[ox,oy],'rot':round(math.degrees(math.atan2(1,0)-math.atan2(vy,vx)),1)}
json.dump(meta,open('eller.json','w')); print(meta)
