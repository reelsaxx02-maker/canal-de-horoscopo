"""Revisión de un vídeo: duración, volumen y lo que se oye frente al guion. Uso: python revisar.py <carpeta del vídeo>"""
import json,os,re,subprocess,sys
import numpy as np
from faster_whisper import WhisperModel
d=os.path.abspath(sys.argv[1]);v=f'{d}/{os.path.basename(d)}.mp4';p=json.load(open(d+'/plan.json'))
r=subprocess.run(['ffmpeg','-hide_banner','-i',v,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
print('duración',p['dur'],'| error al leer' if 'Error' in r else '| se lee bien');print('volumen (debe rondar -14 a -12.5 LUFS, pico < -1):',re.findall(r'I:\s+(\S+) LUFS',r)[-1],re.findall(r'Peak:\s+(\S+) dBFS',r)[-1])
print('ajuste voz/guion por párrafo (mal si < .85):',p['ajuste']);print('GUION:',' '.join(s[2].replace('*','') for s in p['subs']))
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',v,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
print('SE OYE:',' '.join(s.text.strip() for s in WhisperModel('small',device='cpu',compute_type='int8').transcribe(x,language='es')[0]))
