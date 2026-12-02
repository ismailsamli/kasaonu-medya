import cv2, numpy as np
from PIL import Image
im=cv2.imread('host_ana.png',cv2.IMREAD_UNCHANGED).astype(np.uint8)
H,W=im.shape[:2]; rgb=im[:,:,:3].copy(); a=im[:,:,3].copy()
INK=(22,24,27)  # BGR
SWT=(47,47,47)
def save(name,img,alpha,box):
    x0,y0,x1,y1=box; out=np.dstack([img,alpha])[y0:y1,x0:x1]
    cv2.imwrite(f'rig_{name}.png',out); print(name,box)
# --- gövde ---
poly=np.array([(112,476),(150,446),(215,440),(272,448),(298,482),(304,560),(302,690),(300,772),(296,784),(205,790),(118,786),(112,770),(110,690),(108,560)],np.int32)
tm=np.zeros((H,W),np.uint8); cv2.fillPoly(tm,[poly],255)
t_rgb=rgb.copy(); t_a=np.zeros_like(a)
inside=tm>0
t_a[inside]=255
# gövde içindeki ten/kol rengini kazak rengine çevir (kollar silinince)
skin=(rgb[:,:,2].astype(int)-rgb[:,:,0].astype(int))>40
t_rgb[inside&skin]=SWT
# kol iç çizgilerini (sol x<165, sağ x>285) yumuşat: o bantları kazak rengiyle doldur, orijinal detayı sadece orta kısımda tut
band=np.zeros((H,W),bool); band[470:776,108:168]=True; band[470:776,282:306]=True
t_rgb[inside&band]=SWT
cv2.polylines(t_rgb,[poly],True,INK,7,cv2.LINE_AA)
# etek bandı çizgisi
cv2.line(t_rgb,(114,752),(300,752),(30,30,30),5,cv2.LINE_AA)
t_a=cv2.dilate(t_a,np.ones((5,5),np.uint8))
save('govde',t_rgb,t_a,(95,425,320,800))
# --- kafa (boyun dahil) ---
h_a=a.copy(); h_a[454:]=0; h_a[444:454,:165]=0; h_a[446:454,262:]=0
h_a=cv2.morphologyEx(h_a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
save('kafa',rgb,h_a,(0,0,W,475))
# --- bacaklar ---
for name,(x0,x1,px) in {'bacakL':(60,262,150),'bacakR':(195,423,255)}.items():
    l_rgb=rgb.copy(); l_a=a.copy(); l_a[:775]=0; l_a[:,:x0]=0; l_a[:,x1:]=0
    LP=np.array([(40,735),(206,735),(206,830),(197,1000),(212,1040),(258,1078),(256,1146),(40,1146)],np.int32)
    lm=np.zeros((H,W),np.uint8); cv2.fillPoly(lm,[LP],255)
    if name=='bacakL': l_a[lm==0]=0
    else:
        l_a[lm>0]=0
        fillp=np.array([(214,1046),(258,1042),(258,1092),(222,1092)],np.int32)
        fm=np.zeros((H,W),np.uint8); cv2.fillPoly(fm,[fillp],255); fm=(fm>0)&(lm>0)
        l_rgb[fm]=(74,67,64); l_a[fm]=255
    # eller bacak katmanında olmasın
    l_a[(l_rgb[:,:,2].astype(int)-l_rgb[:,:,0].astype(int))>40]=0
    # üstü gövde altında kalsın diye 775 satırını 735'e kadar uzat
    row=l_rgb[790,x0:x1].copy(); ra=a[790,x0:x1].copy()
    for y in range(735,790): l_rgb[y,x0:x1]=row; l_a[y,x0:x1]=np.where(ra>128,255,0)
    if name=='bacakL':
        yy,xx=np.mgrid[0:H,0:W]; edge=140+(np.clip(yy,790,890)-790)*(97-140)/100.0
        cut=(yy<890)&(xx<edge); l_a[cut]=0
        J=l_rgb[830,175].copy(); fill=(yy>=780)&(yy<893)&(xx>=edge)&(xx<158); l_rgb[fill]=J
        cv2.line(l_rgb,(141,735),(141,790),INK,6,cv2.LINE_AA); cv2.line(l_rgb,(141,790),(98,890),INK,6,cv2.LINE_AA)
        lm=np.zeros((H,W),np.uint8); cv2.line(lm,(141,735),(141,790),255,7); cv2.line(lm,(141,790),(98,890),255,7); l_a=np.maximum(l_a,lm)
    else: l_a[:985,301:]=0; cv2.line(l_rgb,(300,735),(300,875),INK,6,cv2.LINE_AA); l_a[735:875,296:303]=255
    l_a=cv2.morphologyEx(l_a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    save(name,l_rgb,l_a,(x0,735,x1,H))
