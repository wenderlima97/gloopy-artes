import sys;sys.path.insert(0,'/tmp/gloopy')
from render3 import *
which=sys.argv[1]
EYE6=dict(EYE,flavor='lime',title='ainda aqui.',titleSize=124,sub='O DROP É DOCE.',tagL='LOTE 001',tagR='Nº 006')
if which=='posts':
    P21=dict(POST,flavor='neo',title='você sentiu.',titleSize=124,sub='O DOCE DO AFTER.',tagR='Nº 021')
    P22=dict(POST,scene='text',flavor='cob',title=['a pista','sabe.'],titleSize=140,titleY=980,cy=520,sub='O DROP É DOCE.',tagR='Nº 022',symR=170,spiralScale=17)
    for n,c in (('post-21',P21),('post-22',P22)):still(c,.3,f'/tmp/gloopy/{n}.png')
elif which=='still':still(EYE6,.30,'/tmp/gloopy/t_eye6.png')
else:video(EYE6,'eye6')
print('done',which)
