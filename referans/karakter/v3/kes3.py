import cv2, numpy as np, json, sys
from scipy import ndimage as ndi
OUT='/home/claude/uret/spr/'
def load_cut(f):
    im=cv2.imread(f); H,W=im.shape[:2]
    near=im.min(2)>238
    lab,n=ndi.label(near); border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(border)); a=(~bg).astype(np.uint8)*255
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(a,(3,3),0)
    return im,a
def save(pfx,name,im,a,mask,box,extra_white_kill=False,noskin=False):
    al=np.minimum(a,mask)
    if noskin:
        sk=((im[:,:,2].astype(int)-im[:,:,0].astype(int))>45); al[sk]=0
    im=im.copy(); solid=(al>200).astype(np.uint8)
    edge=cv2.subtract(cv2.dilate(solid,np.ones((3,3),np.uint8)),cv2.erode(solid,np.ones((5,5),np.uint8)))>0
    lite=(im.min(2)>150)&~((im[:,:,2].astype(int)-im[:,:,0].astype(int))>30)
    im[edge&lite]=(22,20,26)
    if extra_white_kill: al[im.min(2)>238]=0
    x0,y0,x1,y1=box; out=np.dstack([im,al])[y0:y1,x0:x1]
    cv2.imwrite(f'{pfx}_{name}.png',out); cv2.imwrite(OUT+f'{pfx}_{name}.webp',out,[cv2.IMWRITE_WEBP_QUALITY,95])
    return [x0,y0,x1-x0,y1-y0]
def poly(H,W,pts):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(pts,np.int32)],255); return m
def circ(H,W,c,r):
    m=np.zeros((H,W),np.uint8); cv2.circle(m,c,r,255,-1); return m

def main():
    im,a=load_cut("tpose.jpg"); H,W=a.shape; P="t"
    box={}
    # kafa (boyun dahil)
    mm=np.zeros((H,W),np.uint8); cv2.ellipse(mm,(524,455),(62,16),3,0,360,255,-1)
    dark=(im.max(2)<170).astype(np.uint8)*255; mm=cv2.dilate(cv2.bitwise_and(mm,dark),np.ones((5,5),np.uint8))
    im=cv2.inpaint(im,mm,5,cv2.INPAINT_TELEA)
    big=np.zeros((H,W),np.uint8); cv2.ellipse(big,(524,455),(70,22),3,0,360,255,-1)
    ring=cv2.subtract(cv2.dilate(big,np.ones((15,15),np.uint8)),big)
    col=np.median(im[ring>0],axis=0).astype(np.uint8)
    fill=im.copy(); fill[big>0]=col; soft=cv2.GaussianBlur(big,(21,21),0).astype(float)[:,:,None]/255
    im=(im*(1-soft)+fill*soft).astype(np.uint8)
    hm=poly(H,W,[(300,60),(720,60),(720,495),(300,495)])
    low=poly(H,W,[(415,490),(615,490),(615,548),(415,548)])
    g=im.astype(int); notsw=~((g.max(2)>=34)&(g.max(2)<=80)&((g.max(2)-g.min(2))<18))
    hm=cv2.bitwise_or(hm,cv2.bitwise_and(low,(notsw*255).astype(np.uint8)))
    box['kafa']=save(P,'kafa',im,a,hm,(300,60,720,545))
    # gövde
    tm=poly(H,W,[(372,550),(392,516),(440,498),(520,502),(566,507),(588,528),(588,612),(578,640),(578,760),(566,848),(318,850),(318,790),(330,700),(345,640),(372,612)])
    skin=((im[:,:,2].astype(int)-im[:,:,0].astype(int))>45)
    tm2=tm.copy(); tm2[(skin)&(np.arange(H)[:,None]<548)]=0
    box['govde']=save(P,'govde',im,a,tm2,(310,490,595,855))
    # kollar: üst kol (omuz kapağıyla), alt kol (manşet öncesine kadar)
    ARM={'L':[(384,498),(300,508),(160,536),(130,545),(130,645),(200,640),(372,628)],
         'R':[(572,498),(660,508),(780,536),(800,545),(800,645),(740,640),(584,626)]}
    for s,(sx,ex,wx) in {'L':(372,262,170),'R':(582,690,745)}.items():
        am=poly(H,W,ARM[s]); sh=(sx,572 if s=='L' else 570); cap=cv2.bitwise_and(circ(H,W,sh,50),cv2.bitwise_or(am,tm))
        if s=='L':
            ey=577; el=cv2.bitwise_and(circ(H,W,(ex,ey),47),am)
            upm=am.copy(); upm[:, :ex]=0; upm[:, sx-6:]=0; upm=cv2.bitwise_or(cv2.bitwise_or(upm,cap),el)
            fom=am.copy(); fom[:, :wx-6]=0; fom[:, ex:]=0; fom=cv2.bitwise_or(fom,el)
            box['ustkolL']=save(P,'ustkolL',im,a,upm,(ex-50,490,sx+56,660),noskin=True)
            box['altkolL']=save(P,'altkolL',im,a,fom,(wx-10,490,ex+50,660))
        else:
            ey=575; el=cv2.bitwise_and(circ(H,W,(ex,ey),47),am)
            upm=am.copy(); upm[:, ex:]=0; upm[:, :sx+6]=0; upm=cv2.bitwise_or(cv2.bitwise_or(upm,cap),el)
            fom=am.copy(); fom[:, wx+6:]=0; fom[:, :ex]=0; fom=cv2.bitwise_or(fom,el)
            box['ustkolR']=save(P,'ustkolR',im,a,upm,(sx-56,490,ex+50,660),noskin=True)
            box['altkolR']=save(P,'altkolR',im,a,fom,(ex-50,490,wx+10,660))
    # bacaklar (uyluk / baldır)
    LP=[(300,845),(448,845),(448,1060),(470,1100),(470,1200),(300,1200)]
    lm=poly(H,W,LP); rm=cv2.bitwise_not(lm); rm[:845]=0; lm[:845]=0
    for s,m in {'L':lm,'R':rm}.items():
        k=1000
        U=m.copy(); U[k+16:]=0; D=m.copy(); D[:k-16]=0
        x0,x1=(310,480) if s=='L' else (440,650)
        box['bacak'+s+'U']=save(P,'bacak'+s+'U',im,a,U,(x0,830,x1,1200),True)
        box['bacak'+s+'D']=save(P,'bacak'+s+'D',im,a,D,(x0,830,x1,1200),True)
    json.dump(box,open('kutular_t.json','w')); print(box)

if __name__=="__main__": main()
