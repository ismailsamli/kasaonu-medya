# Bilim adamı: tek parça doku + iskelet ağırlıklı örgü (kesme yok)
import cv2, numpy as np, json, math, base64
from scipy import ndimage as ndi
def cutout(f):
    im=cv2.imread(f); near=im.min(2)>238
    lab,n=ndi.label(near); border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    a=(~np.isin(lab,list(border))).astype(np.uint8)*255
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    return im,a
im,a=cutout('tpose_bil.jpg'); H,W=a.shape
# kenar beyaz halesini çizgi rengine çek
solid=(a>200).astype(np.uint8); edge=cv2.subtract(cv2.dilate(solid,np.ones((3,3),np.uint8)),cv2.erode(solid,np.ones((5,5),np.uint8)))>0
lite=(im.min(2)>205); im[edge&lite&(np.abs(im[:,:,0].astype(int)-im[:,:,2].astype(int))<25)]=(30,26,24)
# eller dokudan çıkarılır (yerine el çizimleri gelir)
a[:, :121]=0; a[:, 779:]=0
# ağzı sil
mm=np.zeros((H,W),np.uint8); cv2.ellipse(mm,(451,331),(42,12),-4,0,360,255,-1)
dark=(im.max(2)<150).astype(np.uint8)*255; mm=cv2.dilate(cv2.bitwise_and(mm,dark),np.ones((5,5),np.uint8))
im=cv2.inpaint(im,mm,5,cv2.INPAINT_TELEA)
big=np.zeros((H,W),np.uint8); cv2.ellipse(big,(451,331),(50,18),-4,0,360,255,-1)
ring=cv2.subtract(cv2.dilate(big,np.ones((13,13),np.uint8)),big); col=np.median(im[ring>0],axis=0)
soft=cv2.GaussianBlur(big,(17,17),0).astype(float)[:,:,None]/255; im=(im*(1-soft)+col*soft).astype(np.uint8)
a=cv2.GaussianBlur(a,(3,3),0)
tex=np.dstack([im,a]); cv2.imwrite('doku.png',tex)
# örgü
S=8; m=cv2.dilate((a>0).astype(np.uint8),np.ones((5,5),np.uint8))
ys,xs=np.where(m>0); x0,x1=xs.min()//S*S,(xs.max()//S+1)*S; y0,y1=ys.min()//S*S,(ys.max()//S+1)*S
sm=lambda e0,e1,x: float(np.clip((x-e0)/(e1-e0),0,1))**2*(3-2*float(np.clip((x-e0)/(e1-e0),0,1)))
def bot(x): return 522+(x-115)*25/210
def weights(x,y):
    # 0 gövde,1 kafa,2 üstL,3 altL,4 üstR,5 altR
    for side,xx,(u,f) in [('L',x,(2,3)),('R',900-x,(4,5))]:
        if xx<350 and 395<y<bot(min(max(xx,115),325))+8:
            ts=sm(305,365,xx); arm=1-ts; fo=sm(252,198,xx)
            w={0:ts,u:arm*(1-fo),f:arm*fo}; return w
    if y<408:
        hw=sm(412,385,y); return {1:hw,0:1-hw}
    return {0:1.0}
verts=[];idx={}
gx=list(range(x0,x1+1,S)); gy=list(range(y0,y1+1,S))
def cutzone(x,y): return y>486 and (x<334 or x>566)
def vid(i,j,g='x'):
    k=(i,j,g) if cutzone(gx[i],gy[j]) else (i,j)
    if k not in idx:
        x,y=gx[i],gy[j]; ww=weights(x,y)
        if len(k)==3 and k[2]=='body': ww={0:1.0}
        if len(k)==3 and k[2]=='arm' and sum(v for b,v in ww.items() if b>=2)<.01:
            xx=x if x<450 else 900-x; fo=sm(252,198,xx); u,f=(2,3) if x<450 else (4,5); ww={u:1-fo,f:fo}
        w=sorted(ww.items(),key=lambda kv:-kv[1])[:2]
        while len(w)<2: w.append((0,0.0))
        s=sum(v for _,v in w) or 1
        idx[k]=len(verts); verts.append([x,y,w[0][0],w[1][0],round(w[0][1]/s,4),round(w[1][1]/s,4)])
    return idx[k]
groups={'body':[],'head':[],'arm':[]}
for j in range(len(gy)-1):
    for i in range(len(gx)-1):
        cx,cy=gx[i]+S//2,gy[j]+S//2
        if m[min(cy,H-1),min(cx,W-1)]==0 and m[gy[j]:gy[j+1],gx[i]:gx[i+1]].max()==0: continue
        w=weights(cx,cy); g='arm' if (w.get(2,0)+w.get(3,0)+w.get(4,0)+w.get(5,0))>.5 else ('head' if w.get(1,0)>.5 else 'body')
        q=[vid(i,j,g),vid(i+1,j,g),vid(i+1,j+1,g),vid(i,j+1,g)]
        groups[g]+= [q[0],q[1],q[2],q[0],q[2],q[3]]
mesh={'W':W,'H':H,'v':verts,'tri':groups['body']+groups['head']+groups['arm']}
json.dump(mesh,open('orgu.json','w'))
print(len(verts),'köşe',len(mesh['tri'])//3,'üçgen')
