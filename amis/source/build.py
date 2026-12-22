import re,base64,html
from PIL import Image
D='/home/user/w/amis/'; MT=dict(webp='image/webp',png='image/png')
b64=lambda p,m:'data:%s;base64,%s'%(m,base64.b64encode(open(p,'rb').read()).decode())
sz=lambda n:Image.open(D+'a/'+n+'.webp').size
FORCE=[('Pour tous','#8fd0ff',[(0,'Force Push','Repousse tout devant toi, même les tirs.'),(1,'Levitation','Soulève une créature, un objet ou un bloc, puis lance-le.'),(2,'Force Leap','Saute une deuxième fois en l\'air. Tes chutes ne font plus mal.'),(3,'Saber Throw','Lance ton sabre : il coupe et revient.')]),
('Côté clair','#ffdf7a',[(4,'Mind Trick','Les créatures devant toi t\'oublient un moment.'),(5,'Force Heal','Te soigne, et tes alliés proches aussi.'),(16,'Force Sight','Montre les êtres vivants à travers les murs.'),(17,'Force Barrier','Un dôme qui renvoie les tirs autour de vous.'),(26,'Force Light','Un rayon qui brûle les morts et les serviteurs du côté obscur.')]),
('Côté obscur','#ff9a8c',[(6,'Force Lightning','La foudre frappe les ennemis proches.'),(7,'Force Choke','Soulève ta cible et l\'étrangle.'),(18,'Life Drain','Prend la vie d\'un ennemi pour te soigner.'),(19,'Force Rage','Plus fort et plus rapide, mais ta vie baisse.'),(20,'Corruption','Change un animal paisible en bête à tes ordres.')]),
('Leçons secrètes','#d8b2ff',[(21,'Force Teleport','En un clin d\'œil, tu es là où tu regardes.'),(22,'Stasis','Fige une créature et les tirs qui te visent.'),(23,'Planet Shock','Ton poing ouvre le sol autour de toi.'),(24,'Force Projection','Une image de toi attire les ennemis à ta place.'),(25,'Force Fusion','Un tir chargé, bien plus fort à plusieurs.')])]
SH=[('zwing','Z-wing','Notre chasseur à nous : ailes repliables, deux canons et quatre missiles guidés.'),('xwing','X-wing','Une place, quatre canons et des torpilles. Ouvre les ailes pour tirer.'),('tie','TIE fighter','Une place, deux canons. Rapide et léger, mais sans bouclier.'),('inter','TIE interceptor','Le vaisseau le plus rapide et le plus fragile. Une place et quatre canons aux pointes des ailes.'),('slave','Slave I','Un pilote devant et un tireur à la tourelle.'),('shuttle','Navette impériale','Lente et solide, avec de la place pour des passagers.')]
GR=[('speeder','Speeder Bike','Flotte au-dessus du sable, de l\'eau et de la lave.'),('ski','Ski Speeder','Glisse au sol, puis vole quelques secondes.'),('wheel','Wheel Bike','Roule à fond, ou se lève sur ses pattes.'),('atst','AT-ST','Deux places, des canons, et il écrase ce qui passe dessous.'),('atat','AT-AT','Huit places, une corde pour monter et un speeder dans la soute.')]
BE=[('nexu','Nexu','Il grimpe, puis te saute dessus.'),('acklay','Acklay','Il frappe avec ses griffes.'),('reek','Reek','Il charge tête baissée.'),('krayt','Dragon krayt','Il plonge sous le sable.'),('gorax','Gorax','Il balance une énorme massue.'),('sarlacc','Sarlacc','Il attrape et avale.')]
def card(c):
    n,t,d=c; w,h=sz('v_'+n); return '<li><div class="p"><img src="{{v_%s.webp}}" alt="%s" width="%d" height="%d" loading="lazy"></div><h3>%s</h3><p>%s</p></li>'%(n,t,w,h,t,d)
T=open(D+'page.html').read()
f=''.join('<div style="--c:%s"><h3>%s</h3><ul class="pw">%s</ul></div>'%(c,t,''.join('<li><i style="--x:%d;--y:%d"></i><div><b>%s</b>%s</div></li>'%(k%16%8,k//16*2+k%16//8,n,d) for k,n,d in L)) for t,c,L in FORCE)
R={'@@FORCE':f,'@@SHIPS':''.join(map(card,SH)),'@@GROUND':''.join(map(card,GR)),'@@BEASTS':''.join(map(card,BE)),'@@TH':str(sz('title')[1]),'@@CW':str(sz('cristaux')[0]),'@@CH':str(sz('cristaux')[1]),'@@QW':str(sz('quai')[0]),'@@QH':str(sz('quai')[1]),'@@VW':str(sz('ateliervh')[0]),'@@VH':str(sz('ateliervh')[1]),
 '@@TEMPLES':open(D+'temples.html').read()}
for k,v in R.items(): T=T.replace(k,v)
def head(m):
    f,alt,c=m.groups(); w,h=sz('h_'+f); W,H=sz('sep_'+c); return '<h2 style="--w:%dpx"><img class="sep" src="{{sep_%s.webp}}" alt="" width="%d" height="%d"><img class="big" src="{{h_%s.webp}}" alt="%s" width="%d" height="%d"></h2>'%(w*3//4,c,W,H,f,alt,w,h)
T=re.sub(r'@@H\((\w+),([^,]*),(\w+)\)',head,T)
def film(m):
    n,a=m.group(1),m.group(2); w,h=sz(n); return '<picture><source media="(prefers-reduced-motion:reduce)" srcset="{{%s_s.webp}}"><img src="{{%s.webp}}" alt="%s" width="%d" height="%d" loading="lazy"></picture>'%(n,n,html.escape(a,quote=True),w,h)
T=re.sub(r'\{\{film:(\w+)\|([^}]*)\}\}',film,T)
T=re.sub(r'\{\{f:(\w+)\}\}',lambda m:b64(D+'fonts/'+m.group(1)+'.woff2','font/woff2'),T)
T=re.sub(r'\{\{([\w]+)\.(webp|png)\}\}',lambda m:b64(D+'a/%s.%s'%m.groups(),MT[m.group(2)]),T)
assert '{{' not in T and '@@' not in T; open(D+'sabers_starships_amis.html','w',encoding='utf-8').write(T); print(round(len(T)/1e6,2),'Mo')
