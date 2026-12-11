import cv2, numpy as np, math
from PIL import Image, ImageDraw, ImageFont
FONT='/home/claude/904-request/blog/assets/fonts/Pretendard-Bold.otf'
def fix(name,cx,cy,L,ang,h=7):
    im=cv2.imread(name+'_orig.jpg'); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    rect=cv2.boxPoints(((cx,cy),(L+5,h+3),ang)).astype(np.int32)
    poly=np.zeros(g.shape,np.uint8); cv2.fillPoly(poly,[rect],255)
    roi=g[poly>0]; dark=(g<np.median(roi)-25).astype(np.uint8)*255
    mask=cv2.dilate(cv2.bitwise_and(poly,dark),np.ones((3,3),np.uint8))
    out=cv2.inpaint(im,mask,4,cv2.INPAINT_TELEA)
    pil=Image.fromarray(cv2.cvtColor(out,cv2.COLOR_BGR2RGB)).convert('RGBA')
    S=8; f=ImageFont.truetype(FONT,80); f=ImageFont.truetype(FONT,int(80*L*S/f.getlength('INOX')))
    bb=f.getbbox('INOX'); tl=Image.new('RGBA',(bb[2]+4*S,bb[3]+4*S),(0,0,0,0))
    ImageDraw.Draw(tl).text((2*S,2*S),'INOX',font=f,fill=(55,55,60,235))
    tl=tl.rotate(-ang,resample=Image.BICUBIC,expand=True); tl=tl.resize((tl.size[0]//S,tl.size[1]//S),Image.LANCZOS)
    pil.alpha_composite(tl,(int(round(cx-tl.size[0]/2)),int(round(cy-tl.size[1]/2))))
    pil.convert('RGB').save(name+'.jpg',quality=95); return pil.convert('RGB')
P={'r_sink':(730,1097,23,29),'r_wide':(915,1210,15,38),'r_wide2':(959,1087,20,30),'r_close1':(829,1126,19,40),'r_close3':(815,1139,17,30)}
if __name__=='__main__':
    s=Image.new('RGB',(5*240,2*180),'white')
    for i,(k,(cx,cy,L,a)) in enumerate(P.items()):
        p=fix(k,cx,cy,L,a); c=(cx-30,cy-22,cx+30,cy+23)
        s.paste(Image.open(k+'_orig.jpg').crop(c).resize((240,180)),(i*240,0)); s.paste(p.crop(c).resize((240,180)),(i*240,180))
    s.save('/tmp/logos.png')
