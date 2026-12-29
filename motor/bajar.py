"""Baja una imagen de la biblioteca para dejar sitio al símbolo. Uso: python bajar.py <clave> <píxeles>"""
import sys,os,numpy as np
from PIL import Image
f=os.path.dirname(os.path.abspath(__file__))+'/../biblioteca/'+sys.argv[1]+'.jpg';n=int(sys.argv[2])
a=np.asarray(Image.open(f).convert('RGB')).astype(float)
t=np.repeat(a[:6].mean(0,keepdims=True),n,0)*np.linspace(.2,1,n)[:,None,None]
Image.fromarray(np.concatenate([t,a[:-n]]).clip(0,255).astype('uint8')).save(f,quality=95)
