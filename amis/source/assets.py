"""pictures of the friends' page, small enough for one file"""
import glob,os,sys
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
O='/home/user/w/page/out/'; A='/home/user/w/amis/a/'; G=[p for p in glob.glob('/home/user/kessra-dev/src/kessra/src/main/resources/assets/kessra/textures/gui/**/force_icons.png',recursive=True)][0].rsplit('/',1)[0]+'/'
def still(j):
    src,dst,w,q=j; im=Image.open(O+src); im=im.convert('RGBA' if 'A' in im.getbands() else 'RGB')
    if im.mode=='RGBA' and not dst.startswith('sep_'): im=im.crop(im.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox())
    if dst.startswith('h_'): im.putalpha(im.getchannel('A').point(lambda v:max(0,round((v-34)*255/221)) if v<130 else v if v>200 else round((v-34)*255/221)))  # the render leaves a pale box around the letters
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(A+dst+'.webp',quality=q,method=6)
def film(j):
    n,w,ms,q=j; F=[Image.open(f).convert('RGB') for f in sorted(glob.glob('/tmp/fr_%s/*.png'%n))]; F=[f.resize((w,round(f.height*w/f.width)),Image.LANCZOS) if f.width!=w else f for f in F]
    F[0].save(A+n+'.webp',save_all=True,append_images=F[1:],duration=ms,loop=0,quality=q,method=4); F[len(F)//3].save(A+n+'_s.webp',quality=q)
S=[('hero_full.png','hero',1600,80),('title.png','title',1100,86),('saber_custom.png','atelier',1250,82),('crystals.png','cristaux',1250,84),('fleet_air.jpg','flotte',1250,86),('fleet_ground.png','sol',1250,82),('bench_dock_cut.png','quai',760,82),('bench_workshop_cut.png','ateliervh',760,82),('squad.png','escouade',1250,82),('giant.png','krayt',1250,82),('lineup.png','tenues',1250,84),('m1_jedi.png','t_jedi',1250,82),('m1_sith.png','t_sith',1000,82),('m1_ruine.png','t_ruine',1000,82)]+[('title_%s.png'%n,'h_'+n,900,86) for n in ['temples']+['fr_'+k for k in 'sabres force vaisseaux sol ennemis betes equipement installer debuter'.split()]]+[('divider_%s.png'%n,'sep_'+n,1000,86) for n in 'teal amber violet green blue red'.split()]+[('v_%s.png'%n,'v_'+n,520,82) for n in 'zwing xwing tie inter slave shuttle atat atst ski wheel speeder nexu acklay reek krayt gorax sarlacc'.split()]
M=[(n,600,52,62) for n in ('one','two','double','twin')]+[('zwing',600,48,62),('speeder',600,48,62)]
if __name__=='__main__':
    with ProcessPoolExecutor(3) as x: list(x.map(film,M)); list(x.map(still,S))
    a,b=[Image.open(G+f).convert('RGBA') for f in ('force_icons.png','force_icons2.png')]; k=Image.new('RGBA',(256,128)); k.paste(a.crop((0,0,256,64)),(0,0)); k.paste(b.crop((0,0,256,64)),(0,64)); k.save(A+'icones.png'); Image.open(O+'icon_1.png').resize((64,64),Image.LANCZOS).save(A+'fav.png')
    im=Image.open(O+'designs.gif'); F=[]; D=[]
    for i in range(im.n_frames): im.seek(i); F.append(im.convert('RGB')); D.append(im.info['duration'])
    F[0].save(A+'essais.webp',save_all=True,append_images=F[1:],duration=D,loop=0,quality=66,method=4); F[0].save(A+'essais_s.webp',quality=75)
