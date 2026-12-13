import sys,glob,subprocess,os
from PIL import Image, ImageDraw
slug=sys.argv[1]
d='/tmp/gen/out/tmp_'+slug; os.makedirs(d,exist_ok=True)
subprocess.run(['pdftoppm','-r','36','-png',f'/tmp/gen/out/{slug}_A4.pdf',d+'/p'],stderr=subprocess.DEVNULL)
fs=sorted(glob.glob(d+'/p-*.png')); ims=[Image.open(f) for f in fs]
w,h=ims[0].size; cols=5; rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*(w+8)+8,rows*(h+8)+8),'#888')
for i,m in enumerate(ims):
    x=8+(i%cols)*(w+8); y=8+(i//cols)*(h+8); S.paste(m,(x,y))
    ImageDraw.Draw(S).text((x+4,y+h-14),str(i+1),fill='black')
S.save(f'/tmp/gen/out/prev/{slug}.jpg',quality=82)
import shutil; shutil.rmtree(d)
