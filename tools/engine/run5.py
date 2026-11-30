import sys;sys.path.insert(0,'/tmp/gloopy')
from render3 import *
which=sys.argv[1]
SIG5=dict(SIG,flavor='lime',title='ouve o sinal.',titleSize=118,sub='O DROP É DOCE.',tagL='LOTE 001',tagR='Nº 005')
if which=='posts':
    P19=dict(POST,flavor='lime',title='você viu.',titleSize=124,sub='O DOCE DO AFTER.',tagR='Nº 019')
    P20=dict(POST,scene='text',flavor='cob',title=['ainda é','cedo.'],titleSize=140,titleY=980,cy=520,sub='O DROP É DOCE.',tagR='Nº 020',symR=170,spiralScale=17)
    for n,c in (('post-19',P19),('post-20',P20)):still(c,.3,f'/tmp/gloopy/{n}.png')
elif which=='still':still(SIG5,.30,'/tmp/gloopy/t_sig5.png')
else:video(SIG5,'sig5')
print('done',which)
