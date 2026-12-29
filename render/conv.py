import glob,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ProcessPoolExecutor as X
from PIL import Image,ImageEnhance as E
def f(p):
    n=os.path.basename(p)[:-4];m=Image.open(p).convert('RGB');m=m.point([round(255*(i/255)**.86) for i in range(256)]*3);m=E.Color(m).enhance(1.16);m=E.Contrast(m).enhance(1.05)
    m.save(f'{ROOT}/img/{n}.webp',quality=84,method=4)
if __name__=='__main__':
    with X(2) as x:list(x.map(f,glob.glob(ROOT+'/render/out/*.png')))
