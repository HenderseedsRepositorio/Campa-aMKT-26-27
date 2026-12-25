# portada del reel: portada.py salida.jpg
import sys;from textos5 import *
o=cv2.imread('/tmp/claude-0/s/039252651263/scratchpad/fin/s1c_0056.png')[...,::-1].astype('f4')/255
franja(o,240,700,.30);renglon(o,9,[('FELIZ',PAP),('NAVIDAD',AM)],470,166,0,99)
franja(o,1420,1800,.40);logo(o,540,1600,440,1);Image.fromarray((o.clip(0,1)*255).astype('u1')).save(sys.argv[1],quality=93)
