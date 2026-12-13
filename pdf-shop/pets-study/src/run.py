import sys,os
OLD=set()
sys.path.insert(0,'/tmp/gen')
from products2 import *
out='/tmp/gen/out'; os.makedirs(out,exist_ok=True)
import subprocess,glob
only=sys.argv[1:]
for slug,sp in PR.items():
    if only and slug not in only: continue
    if not only and os.path.exists(f'{out}/{slug}_A4.pdf') and slug in OLD: continue
    sp['_thumbs']=None
    build(sp,'A4',f'{out}/{slug}_A4.pdf')
    td=f'/tmp/gen/th_{slug}'; os.makedirs(td,exist_ok=True)
    subprocess.run(['pdftoppm','-r','70','-png','-f','2','-l','4',f'{out}/{slug}_A4.pdf',td+'/t'],stderr=subprocess.DEVNULL)
    sp['_thumbs']=sorted(glob.glob(td+'/t-*.png'))
    for f in ('A4','Letter'): build(sp,f,f'{out}/{slug}_{f}.pdf')
    print('built',slug)
