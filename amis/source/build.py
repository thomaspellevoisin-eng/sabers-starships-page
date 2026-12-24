"""the friends' page: the CurseForge page as it is, in one file with its pictures inside, plus how to install and start"""
import base64,glob,html,os,re,sys
sys.path.insert(0,'/home/user/w/page')
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import build
D='/home/user/w/amis_en/'; I=build.I; JAR='sabers-and-starships-1.20.1-2.16.1.jar'; VERSION='2.16.1'
START=[
('h','Install'),
('n',['Install **Forge 47.4.0 or newer** for Minecraft 1.20.1. With the CurseForge app or Prism, make a 1.20.1 profile and pick Forge.','Open the `mods` folder of that profile and put in the file you received, `%s`, with **Epic Fight** and **GeckoLib**. If you had an older file of the mod, take it out, above all 2.12.0 and 2.15.0: the first crashes as soon as somebody holds a blaster, the second near the hamlets of Endor. Your worlds open as before. The temples already in them keep their old trials, and the new trials wait in the temples you have yet to reach. A temple that lava or a cave had blocked mends itself when you come near. A mother ship you already have updates by itself and keeps what you put in it. If you left it above the Nether or the End, it is now above the Overworld.'%JAR,'**TaCZ** and the Star Wars gun pack are no longer needed: every soldier, crate and trader has our own blasters now. If you already play with them, you can keep them, with TaCZ 1.1.8 or newer. If you take TaCZ out, the blasters and ammo of the pack turn into ours for good, and the guns and placed tables of TaCZ itself are lost. The server and every player make the same choice.','To play together, the server and every player need the same files, and change them at the same time.']),
('p','This file is not for the Star Wars: Reborn modpack, which already holds the mod. Twice the same mod, and the game would not start.'),
('t',['Mod','Version','Needed'],[['Minecraft and Forge','1.20.1, Forge 47.4.0 or newer','Yes'],[build.EF,'20.14 or newer','Yes'],[build.GL,'4.2 or newer','Yes'],['[playerAnimator](https://modrinth.com/mod/playeranimator)','For Forge 1.20.1','Recommended, for finishing moves'],['[JEI](%sjei)'%build.CF,'For Forge 1.20.1','Optional, shows the recipes']]),
('h','First steps'),
('n',['Mine **kyber** below level 16, mostly in deepslate. Bring back iron, gold, redstone and a diamond too.','Craft an **Ancient Alloy** from 4 gold ingots, 4 iron ingots and 1 diamond. Then craft the **Lightsaber Workshop** from 4 iron ingots, 1 kyber shard, 2 redstone, 1 crafting table and the alloy.','Build your hilt, set your crystal, then press **Y** to light your saber.','Craft a **Pathfinder** from 1 compass, 1 kyber shard, 3 amethyst shards and 2 gold ingots, and follow it to a temple. The holocron asks you to choose a side, for good.','Press **K** to open the Force tree and spend your points. The **Journal** gives you quests, and the **Guide** explains every item, with its recipe.','Craft a **Blaster Workbench** from 2 copper ingots, 1 redstone, 4 iron ingots and 1 smithing table. Gas cartridges come four at a time from 3 iron nuggets, 1 redstone and 1 gunpowder.','Craft a **Vehicle Workshop** for a speeder, then a **Ship Dry Dock** for a starship. The dock also takes credits, and the quests of the Journal pay them.','Fit a hyperdrive on your ship, fill it with Kessrine, and climb until the star chart opens: **Tatooine** and **Endor** are one jump away. The Ship Mechanic of Mos Eisley sells gas for the way back. On Endor, nobody does.','Later, search the chests of the End cities for a distress beacon. It leads to your mother ship.']),
('h','Where to find it'),
('t',['Ore','Where'],[['Kyber','Everywhere, below level 16'],['Cortosis','Everywhere, below level -8'],['Beskar and phrik','Everywhere, below level -16'],['Cryo crystal','Snowy biomes, above level 0'],['Kessrine vents','Deserts, badlands and savannas']]),
('h','Controls'),
('t',['Action','Key'],[['Light or turn off a saber','Y'],['Guard and deflect','Right click, saber lit'],['Weapon technique','Hold left click, once it is charged'],['Force powers 1 to 4','Z X C V (W X C V on AZERTY)'],['Journal, Guide and Force tree','K'],['Fire and aim a blaster','Left click and right click'],['Change the gas of a blaster','R'],['Single shots, bursts or automatic fire','G'],['Look at your blaster','H'],['Land a ship','Hold sneak, or press J once'],['Open the wings of the X-wing','N, in flight'],['Change seat, or go straight to the pilot\'s seat','F'],['Get up and walk about aboard','Hold a walking key'],['Help for the walkers','H']]),
('p','Every command of the mod starts with `/swr`. Almost all of them need cheats.'),
('p','**Do you play with shaders?** Oculus also uses **R** to reload them and **K** to turn them off. With our mod, **K** only opens our menu, and **R** only works the blaster while one of ours is in your hand. To keep both keys of Oculus, move them in Options, Controls, Key Binds, for example to **-** and **F6**.'),
]
def page():
    B=list(build.B); i=next(k for k,b in enumerate(B) if b[0]=='n'); j=next(k for k,b in enumerate(B) if b==('i',[('divider_blue.png','')]) and k>i); B[i:j]=START
    build.B=B; return build.to_html(lazy=True)
FILMS=dict(fight_one=('/tmp/cap_fight_one/',50),fight_two=('/tmp/cap_fight_two/',50),fight_double=('/tmp/cap_fight_double/',50),fight_twin=('/tmp/cap_fight_twin/',50),finish_force=('/tmp/cap_finish_force/',50),finish_double=('/tmp/cap_finish_double/',50),ship_down=('/tmp/cap_ship_down/',80),patrol=('/tmp/cap_patrol/',100),zwing=('/tmp/cap_zwing/',50),speeder=('/tmp/cap_speeder/',50))
def small(f):
    """a picture of the page as webp; films come from their frames, and keep a still for people who want no motion"""
    n,e=os.path.splitext(f); o=D+'a/'+n+'.webp'
    if e=='.gif':
        if n in FILMS: d,ms=FILMS[n]; F=[Image.open(p).convert('RGB') for p in sorted(glob.glob(d+'*.png'))]; T=ms
        else: F=[Image.open(p).convert('RGB') for p in sorted(glob.glob(build.O+'design_*.png'))]; T=900
        F[0].save(o,save_all=True,append_images=F[1:],duration=T,loop=0,quality=70 if n in FILMS else 82,method=4); F[len(F)//3].save(D+'a/'+n+'_s.webp',quality=82); return
    im=Image.open(I+f); im=im.convert('RGBA' if 'A' in im.getbands() else 'RGB'); im.save(o,quality=86,method=6)
b64=lambda p,m:'data:%s;base64,%s'%(m,base64.b64encode(open(p,'rb').read()).decode())
if __name__=='__main__':
    os.makedirs(D+'a',exist_ok=True); H=page(); used=sorted(set(re.findall(r'images/([\w.]+)',H))|{'icon_1.png','banner.png'})
    if '--images' in sys.argv:
        with ProcessPoolExecutor(3) as x: list(x.map(small,used))
        Image.open(I+'icon_1.png').resize((64,64),Image.LANCZOS).save(D+'a/fav.png'); Image.open(I+'banner.png').save(D+'a/banner.webp',lossless=True)
    w=lambda n:b64(D+'a/%s.webp'%n,'image/webp')
    H=re.sub(r'<img src="images/(\w+)\.gif"([^>]*)>',lambda m:'<picture><source media="(prefers-reduced-motion:reduce)" srcset="%s"><img src="%s"%s></picture>'%(w(m.group(1)+'_s'),w(m.group(1)),m.group(2)),H)
    H=re.sub(r'src="images/(\w+)\.\w+"',lambda m:'src="%s"'%w(m.group(1)),H)
    T=open(D+'page.html').read()
    for k,v in {'{{ARTICLE}}':H,'{{SUMMARY}}':html.escape(build.SUMMARY),'{{ICON}}':w('icon_1'),'{{BANNER}}':w('banner'),'{{FAV}}':b64(D+'a/fav.png','image/png'),'{{PIXEL}}':b64(D+'fonts/pixelify.woff2','font/woff2'),'{{FIG}}':b64(D+'fonts/figtree.woff2','font/woff2'),'{{VERSION}}':VERSION}.items(): T=T.replace(k,v)
    assert '{{' not in T and 'images/' not in T; open(D+'sabers_starships_amis.html','w',encoding='utf-8').write(T); print(round(len(T)/1e6,2),'MB',len(used),'pictures')
