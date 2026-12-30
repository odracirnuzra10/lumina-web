# Imágenes de ciencia de los posts, pasadas a la web: se apagan solas en el negro piano.
# Las fotos de origen están fuera del repo (carpeta lumina/grilla-educativa/.fuente/fotos); A es la ruta de esa carpeta.
import numpy as np,cv2
from PIL import Image,ImageEnhance
A='/home/claude/w/ia/';O='/home/claude/lumina-web/img/panos/'
sm=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
def nube(h,w,g,sem=3):
    r=np.random.default_rng(sem);a=np.zeros((h,w),np.float32)
    for k,s in((1,g),(.5,g/2.4),(.28,g/6)):a+=k*cv2.resize(r.normal(0,1,(int(h/s)+3,int(w/s)+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
    return a/a.std()
def hace(sal,src,box=None,w=760,rot=0,sat=.88,negro=8,l=0,t=0,r=0,b=0,am=14,luz=1.0,q=80):
    """l,t,r,b: largo del difuminado como fracción del lado"""
    im=Image.open(A+src).convert('RGB');im=im.crop(box) if box else im
    if rot:im=im.rotate(rot,expand=True)
    im=ImageEnhance.Color(im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)).enhance(sat)
    a=np.asarray(im).astype(np.float32);h=a.shape[0]
    L=a@np.array([.3,.59,.11],np.float32);L=cv2.GaussianBlur(np.clip((L-cv2.GaussianBlur(L,(0,0),22))/45,-1,1),(0,0),.8)*.35
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);n=nube(h,w,w*.16)*am;m=np.ones((h,w),np.float32)
    for d,f,lado in((xx,l,w),(yy,t,h),(w-1-xx,r,w),(h-1-yy,b,h)):
        if f:
            g=f*lado;u=(d+n)/g;m*=sm(u+L*np.clip(4*u*(1-u),0,1)*.6)*sm(d/(g*.3))
    a=np.clip((a-negro)*255/(255-negro),0,255)*luz
    mc=np.clip(m,1e-5,1)[...,None]**np.array([.82,1,1.12],np.float32)
    Image.fromarray(np.clip(a*mc,0,255).astype('uint8')).save(f'{O}ciencia-{sal}.webp',quality=q,method=6)
if __name__=='__main__':
    hace('capas','capas-ia-negra.jpg',(40,150,1000,1240),1100,r=.55,b=.2,t=.06,am=20)
    hace('colageno','ia-helice.jpg',None,800,t=.08,b=.12)
    hace('uv','ia-tres-luces.jpg',(1120,70,1720,960),760,l=.45,r=.3,t=.2,b=.25,sat=.5)
    
    hace('poros','ia-tres-luces.jpg',(560,80,1090,950),760,l=.35,r=.35,t=.22,b=.25)
    hace('grasa','capas-ia-negra.jpg',(70,740,690,1215),1000,t=.5,r=.4,b=.12)
    hace('parpado','ia-piel-mayor.jpg',(0,0,620,1000),760,r=.4,b=.45,t=0)
    hace('adn','ia-adn.jpg',(150,0,950,1500),800,t=.1,b=.16)
    hace('agujas','ia-agujas.jpg',(0,0,1100,1400),900,l=.12,r=.3,b=.35)
    hace('fibroblasto','ia-fibroblasto.jpg',None,1300,r=.1)
    hace('fibroblasto-v','ia-fibroblasto.jpg',(0,150,1500,1050),800,rot=-90,b=.12)
    hace('fibras','ia-malla.jpg',(0,60,1500,800),760,rot=90,t=.14,b=.1)
    hace('agua','ia-gota.jpg',(0,0,1500,1200),1300,r=.08,l=.05)
    hace('agua-v','ia-gota.jpg',(60,150,800,1060),800,l=.12,r=.25,t=.15,b=.15)
    hace('fibras-h','ia-malla.jpg',None,1300,r=.08,t=.06,b=.06)
    hace('nervio','ia-nervio.jpg',(100,250,1000,1700),800,b=.25,l=.12,r=.12)
    hace('hialuronico','ia-hialuronico.jpg',(200,0,900,1500),760,t=.1,b=.12)
