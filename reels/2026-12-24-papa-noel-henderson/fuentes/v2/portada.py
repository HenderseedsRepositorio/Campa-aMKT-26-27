# portada del reel: portada.py salida.jpg
import sys;from textos import *
o=cv2.imread('/tmp/claude-0/s/039252651263/scratchpad/fin/s1b_0056.png')[...,::-1].astype('f4')/255
franja(o,240,700,.30);renglon(o,9,[('PAPÁ',PAP),('NOEL',PAP),('PASÓ',PAP)],430,132,0,99);renglon(o,9,[('POR',PAP),('HENDERSON',AM)],590,132,0,99)
logo(o,250,1590,330,1);Image.fromarray((o.clip(0,1)*255).astype('u1')).save(sys.argv[1],quality=93)
