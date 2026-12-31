"""Encoge y baja un retrato para dejar sitio al nombre y al símbolo; los bordes se funden en negro.
Uso: python encoger.py <clave> <escala> <píxeles de arriba>   (parte siempre de la imagen que hay: hazlo una sola vez)"""
import sys,os,numpy as np
from PIL import Image
f=os.path.dirname(os.path.abspath(__file__))+'/../biblioteca/'+sys.argv[1]+'.jpg';e=float(sys.argv[2]);y=int(sys.argv[3])
im=Image.open(f).convert('RGB');W,H=im.size;w,h=round(W*e),round(H*e);a=np.asarray(im.resize((w,h),Image.LANCZOS)).astype(float)
r=lambda n,k:np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/k,0,1);s=lambda u:u*u*(3-2*u)
v=np.clip(np.arange(h)/70,0,1)
if y+h<H:v=np.minimum(v,np.clip(np.arange(h)[::-1]/70,0,1))
a*=(s(r(w,90))[None]*s(v)[:,None])[...,None];o=np.zeros((H,W,3));x=(W-w)//2;q=min(h,H-y);o[y:y+q,x:x+w]=a[:q]
Image.fromarray(o.clip(0,255).astype('uint8')).save(f,quality=95)
