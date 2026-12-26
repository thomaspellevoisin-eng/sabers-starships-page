"""the text of the page, once, written out three ways: Markdown, HTML for the CurseForge editor, and the private preview"""
import html,re,os,shutil,sys,random
sys.path.insert(0,'/home/user/w/page')
import numpy as np
from PIL import Image,ImageDraw
O='/home/user/w/page/out/'; P='/home/user/w/pub/'; I=P+'images/'
os.makedirs(I,exist_ok=True)
def clean(im,cut=24,px=26):
    """the far haze of the glow made a faint box round the picture: it goes, and the rest dies before the edge"""
    a=np.asarray(im).astype(np.float32); al=np.clip((a[:,:,3]-cut)/(255-cut),0,1)*255; h,w=al.shape; f=lambda n,p:np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/p,0,1); m=np.minimum(f(h,min(px,h//5))[:,None],f(w,px)[None]); al=np.where(al>200,al,al*m); a[:,:,3]=al; return Image.fromarray(a.astype(np.uint8),'RGBA')
def img(src,dst,w=None):
    if dst.endswith('.gif'): shutil.copy(O+src,I+dst); return
    im=Image.open(O+src)
    if src.startswith(('title','divider')): im=clean(im.convert('RGBA'))
    if w and im.width!=w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im=im.convert('RGB') if dst.endswith('jpg') else im; im.save(I+dst,**(dict(quality=92) if dst.endswith('jpg') else dict(compress_level=9)))
img('title.png','title.png',1250); img('hero.jpg','hero.jpg')
for n in 'teal amber violet green blue red'.split(): img('divider_%s.png'%n,'divider_%s.png'%n)
for n in 'sabers force temples ships mother tatooine endor blasters enemies gear start faq'.split(): img('title_%s.png'%n,'heading_%s.png'%n)
for n in 'one two double twin'.split(): img('fight_%s.gif'%n,'fight_%s.gif'%n)
img('workshop_screen.png','workshop_screen.png'); img('blaster_screen.png','blaster_screen.png'); img('grid_blasters.png','blasters_all.png')
for a,b in (('falcon_card.png','millennium_falcon.png'),('falcon_rooms.png','falcon_rooms.png'),('kylo_card.png','kylo_shuttle.png'),('mother_ship.png','mother_ship.jpg'),('mother_halls.png','mother_halls.png'),('mother_rooms.png','mother_rooms.png'),('mother_map.png','mother_map.jpg'),('tatooine_town.png','tatooine_town.jpg')): img(a,b)
for n in 'zwing speeder ship_down finish_force finish_double patrol'.split(): img(n+'.gif',n+'.gif')
for n in 'temple_trials force_tree blasters_hand walk_inside tatooine_trip tatooine_places'.split(): img(n+'.png',n+'.png')
for a,b in (('crystals_card','crystals'),('force_powers','force_powers'),('bench_dock','ship_dry_dock'),('bench_workshop','vehicle_workshop'),('lineup','outfits')): img(a+'.png',b+'.png')
for a,b in (('squad.png','squad.jpg'),('giant.png','krayt.jpg'),('grid_creatures.png','creatures_all.png')): img(a,b)
for a,b in (('saber_custom.png','saber_build.png'),('designs.gif','saber_designs.gif'),('m1_jedi.png','temple_jedi.jpg'),('m1_sith.png','temple_sith.jpg'),('m1_ruine.png','temple_lost.jpg'),('fleet_air.jpg','starships.jpg'),('grid_ships.png','starships_all.png'),('fleet_ground.png','vehicles.jpg'),('grid_ground.png','vehicles_all.png')): img(a,b)
for n in 'forge sides epicfight geckolib tacz'.split(): img('badge_%s.png'%n,'badge_%s.png'%n)
for i in range(1,5): img('icon_%d.png'%i,'icon_%d.png'%i)
for a,b in (('title_ground_teal.png','heading_ground.png'),('endor_village.png','endor_village.jpg'),('endor_places.png','endor_places.png'),('ewoks.png','ewoks.png'),('endor_journal.png','endor_journal.jpg')): img(a,b)
SUMMARY='Fight with lightsabers and blasters, learn the Force, fly starships and visit Tatooine and Endor, with vehicles, droids, enemies and giant creatures to face.'
CF='https://www.curseforge.com/minecraft/mc-mods/'
EF,GL,TZ,CR=('[Epic Fight](%sepic-fight-mod)'%CF,'[GeckoLib](%sgeckolib)'%CF,'[TaCZ](%stimeless-and-classics-zero)'%CF,'[Create](%screate)'%CF)
# ('i',[(file,alt)...]) pictures on one line; ('p',text); ('c',text) centred; ('h',text); ('l',[...]); ('n',[...]); ('t',head,rows)
B=[
('i',[('title.png','Star Wars: Sabers & Starships')]),
('c','**Lightsabers that hit hard. A Force you grow into. Starships you build, fuel and fly.**'),
('i',[('badge_forge.png','Forge 1.20.1'),('badge_sides.png','Required on client and server')]),
('i',[('badge_epicfight.png','Epic Fight required'),('badge_geckolib.png','GeckoLib required')]),
('i',[('hero.jpg','A fighter in desert gear with a lit saber, a speeder bike and a Z-wing on a landing pad at dusk')]),
('p','Sabers & Starships adds lightsabers with full animated combat, 19 Force powers, blasters you build and refit, starships and ground vehicles, troopers and droids that fight as a squad, and giant creatures to hunt. It also hides temples in the dimensions you already know, a mother ship to bring back to life in orbit, and two planets to visit, Tatooine and Endor. There is no story to follow: drop it into any Forge 1.20.1 pack and play your own adventure.'),
('c','*The pictures on this page are rendered with the mod\'s own models. They are not in-game screenshots.*'),
('i',[('divider_teal.png','')]),
('i',[('heading_sabers.png','Lightsabers')]),
('c','**Four ways to fight, each with its own stance, combos, guard and finishing moves.**'),
('i',[('fight_one.gif','One-handed saber combo'),('fight_two.gif','Two-handed saber combo')]),
('i',[('fight_double.gif','Double-bladed saber combo'),('fight_twin.gif','Twin sabers combo')]),
('t',['Saber','Stance','Made for'],[['**One hand**','Blade upright beside the head, free hand open in front','Quick blows, and a leap at the enemy'],['**Two hands**','Both fists at the shoulder, blade raised','The heaviest blows, and a slam that breaks the ground'],['**Double blade**','Hilt across the body, both hands on it','A whirl that hits all around you as you advance'],['**One in each hand**','One blade raised, the other behind the shoulder','Cuts from both sides, with two blades and two colours if you like']]),
('l',['**Guard and deflect.** Hold right click to block a blade or send blaster bolts back. Raise it just before the blow, and it stuns.','**Lock blades.** Two sabers cross, touch and hold, whatever the saber you carry. Hammer attack to break through.','**Keep moving.** You walk, run and crouch with your saber ready, and every blow starts from your stance and comes back to it.','**Throw it.** The saber cuts its way out and comes back to your hand.']),
('i',[('finish_force.gif','A finishing move: a stormtrooper pulled by the Force onto the blade'),('finish_double.gif','A finishing move with the double-bladed saber')]),
('p','**Finish the fight.** The blow that kills can open a short scene. Each kind of saber has its own, and they work on every enemy, zombies and golems included. Break the guard of an enemy, and your next blow finishes the fight this way whenever there is room.'),
('i',[('saber_build.png','A hilt taken apart: pommel, handle, switch, emitter and crystal, with 7 metals and 8 detail colours')]),
('p','At the **Lightsaber Workshop**, you put your saber together piece by piece: pommel, handle, switch and emitter, then the metal and the colour of its details. Every part is shown as a picture, and the screen tells you what is missing from your bag. Pick a kyber crystal for the blade, give your saber a name, and build it. A double-bladed saber adds a coupler between its two hilts, and the cross guard comes in four shapes.'),
('i',[('workshop_screen.png','The screen of the Lightsaber Workshop: two sabers with their own colours, the crystals in the bag and what is still missing')]),
('i',[('saber_designs.gif','Eleven sabers made at the workshop, one part changing at a time')]),
('i',[('crystals.png','Seven crystal colours: blue, green, yellow, orange, red, purple and white')]),
('c','**Seven kyber crystals, and a black saber for those who earn it.**'),
('i',[('divider_blue.png','')]),
('i',[('heading_force.png','The Force')]),
('c','**19 powers, three levels each. Light or dark: a holocron asks you once.**'),
('i',[('force_powers.png','Core, light, dark and secret Force powers')]),
('i',[('force_tree.png','The Force in the K menu: your keys on the left, the powers in the middle, what each level does on the right')]),
('l',['**Core powers** come first: push, levitate, leap and throw your saber. You can walk, run and jump while you hold something in the air.','**A holocron**, Jedi or Sith, opens one side for good.','**Secret powers** are rare finds, for those who explore.','**Five masteries** shape your build: Force Pool, Meditation, Attunement, Saber Affinity and Force Resilience.','**One screen for all of it.** Press **K**, pick a power, read what each level does, press **Learn**, then choose its key.']),
('i',[('divider_red.png','')]),
('i',[('heading_temples.png','Temples')]),
('c','**Ancient places to find in the dimensions of Minecraft.**'),
('i',[('temple_jedi.jpg','The Jedi temple: white stone and green light, cut into a mountain')]),
('i',[('temple_sith.jpg','The courtyard of the Sith temple in the Nether, between pillars of red light')]),
('i',[('temple_lost.jpg','The lost sanctum of the End, half white and half black')]),
('i',[('temple_trials.png','Six trials of the temples: the singing bells, the rising stones, the scales, the circle of masks, the altar and the chained lords')]),
('p','**Every temple tests you.** In the Jedi temple, answer the song of the bells, stand still to make the stones rise, balance the scales, walk calmly past the darts, then lead the light from mirror to mirror. In the Sith temple, hold the circle under four masks, give the altar a little of your life, and turn four chained lords towards their throne. You need no power for any of them, and a mistake only starts the trial again.'),
('l',['**Three places, three dimensions.** Jedi temples in the Overworld, Sith temples in the Nether and lost sanctums in the End. No other world and no other pack needed.','**Wake the Force.** Trials and a guardian protect each holocron. Your first one wakes the Force in you.','**Learn rare techniques.** Guardians and chests keep the memory crystals, one for each technique.','**Find your way.** Craft a **Pathfinder** and it leads you to the right temple.']),
('i',[('divider_amber.png','')]),
('i',[('heading_ships.png','Starships')]),
('c','**Real cockpits, real guns, real landings.**'),
('i',[('starships.jpg','The eight starships of the mod above a desert planet')]),
('i',[('starships_all.png','Z-wing, X-wing, TIE fighter, TIE interceptor, Slave I and Imperial shuttle')]),
('l',['**Z-wing.** Our own fighter: folding wings, two cannons and four guided missiles.','**X-wing.** One seat, four guns and torpedoes. Open the wings to fire.','**TIE fighter.** One seat, two guns. Fast, light and without shields.','**TIE interceptor.** The fastest ship, and the most fragile. One seat, four cannons at the points of its wings.','**Slave I.** A pilot in front and a gunner at the turret.','**Imperial shuttle.** Slow, with a thick hull, folding wings and room for passengers.','**Kylo Ren\'s command shuttle.** As tall as in the film, with the strongest hull and thirteen seats. In flight its wings spread 49 blocks from tip to tip.','**Millennium Falcon.** Thirty-two blocks long. Two gunners aim the turrets themselves, the pilot has guided missiles, and everyone else can walk about inside, even in flight.']),
('i',[('millennium_falcon.png','The Millennium Falcon, landed on its legs and in flight')]),
('i',[('falcon_rooms.png','Inside the Millennium Falcon: the common room, the cockpit, the table and the upper turret')]),
('i',[('kylo_shuttle.png','Kylo Ren\'s command shuttle, landed and in flight with its wings unfolded')]),
('p','The last two are too big for the dock. Order them there, with their parts or with credits, and a pilot flies them to you. You can also have them built as an item, and set them down where you like.'),
('p','**Get up and walk about.** Right click the Falcon, a shuttle or the AT-AT, and you step in on your feet. Walk to the cockpit, right click the seat at the controls, and take off. While a friend flies, hold a walking key to get up from your own seat, even in flight.'),
('i',[('walk_inside.png','On your feet aboard: the hold and the head of the AT-AT, the cabin and the cockpit of the Imperial shuttle and of Kylo Ren\'s shuttle')]),
('i',[('zwing.gif','The Z-wing in flight')]),
('i',[('ship_down.gif','A TIE fighter shot down: it blows up, falls apart and burns on the ground')]),
('p','**Every shot counts.** Bolts of light leave the guns, and sparks fly where they hit. A ship that is shot down blows up, falls apart and burns on the ground, and no block is broken. Mind the mountains: a crash at full speed destroys your own ship.'),
('c','**Hold sneak to go down and land, or press J once and the ship lands by itself.**'),
('i',[('ship_dry_dock.png','Ship Dry Dock: 12 x 12 blocks, builds starships from real parts')]),
('p','Craft the airframe, engines, avionics and hyperdrive, bring them to the **Ship Dry Dock**, and watch your ship come together. Every machine burns **Kessrine**: find a vent, place a Gas Extractor on it, fill canisters and refuel at a Fuel Station.'),
('i',[('divider_blue.png','')]),
('i',[('heading_mother.png','Mother ship')]),
('c','**Your base in space, in real blocks.**'),
('i',[('mother_ship.jpg','The mother ship above the Overworld, with its great hangar open, Slave I and two TIE fighters')]),
('p','Look for a **distress beacon** in the chests of the End cities. Use it, then fly up to the edge of space: a great ship drifts in orbit, without power. Clear out the looters, start the reactor, and you are its captain.'),
('i',[('mother_halls.png','The bridge with its blue globe, and the great hangar with the Millennium Falcon, Kylo Ren\'s shuttle and an X-wing on its places')]),
('l',['**Repair it room by room.** Fifteen rooms to bring back. Signs show the way, and a blue hologram floats above everything you can use.','**Live aboard.** Furnaces and brewing stands without fuel, crops you pick with one click, a station that mends your armor, and another that sorts your bag into the hold.','**Raise your droids.** Four fabricators, 14 more battle droids, and a station that lines them up as guards in the hangar.','**Park your fleet.** Fly in through the great door and land where you like. Twelve places, four of them for the biggest ships. Ships refuel and mend there once the right rooms work.','**Jump.** From the blue globe on the bridge, the whole ship goes from the Overworld to Tatooine or Endor, with everyone aboard. If it cannot leave yet, the screen says why and takes you to the repair.','**Fly with friends.** Up to eight in your crew, and you choose who may repair and who may jump.','**Defend it.** TIE fighters attack from time to time. Take a ship and shoot them down, or repair the defence post: its turrets fire by themselves.']),
('i',[('mother_rooms.png','Inside the ship: kitchen, armoury, droid workshop, infirmary, cargo hold, quarters, library, greenhouse, and a corridor with its signs')]),
('i',[('mother_map.jpg','The map opened by the globe: Endor is chosen, with the Overworld and Tatooine on either side')]),
('i',[('divider_amber.png','')]),
('i',[('heading_tatooine.png','Tatooine')]),
('c','**A desert planet to visit as you like.**'),
('i',[('tatooine_town.jpg','Mos Eisley from above, with an X-wing in its great landing bay')]),
('p','Fit a **hyperdrive** on a ship and climb straight up until the star chart opens, with the Overworld, Tatooine and Endor. A jump burns 40 litres of Kessrine, and the way home brings you back to where you left.'),
('i',[('tatooine_trip.png','The way to Tatooine: choose a planet on the star chart, jump, land')]),
('l',['**Mos Eisley.** Streets, a bazaar, landing bays, and a cantina with its band. The town builds itself on your first visit, in a minute or two.','**Eleven kinds of traders.** Blaster, ship and speeder parts, blueprints, hilts, kyber, even a hyperdrive. You can also make all of it yourself.','**Credits to earn.** Take a contract from the bounty board of the cantina, follow the quests of the Journal, or sell the pearl of a krayt dragon. Set in a saber, that pearl makes it hit 15% harder.','**Imperial bases.** Thirteen stormtroopers, an officer and a probe behind a wall. Bring the officer down, and the armoury opens. Three days after the last soldier falls, the garrison is back and the crates are full again.','**The desert.** Villages, farms, Tusken camps, wrecks, caves and caravans.','**Two giants.** The krayt dragon sleeps in its den, and the Sarlacc waits at the bottom of its pit. Come with friends.']),
('i',[('tatooine_places.png','Six places of Tatooine: the bazaar, the cantina and the market hall of Mos Eisley, a landing bay with the Falcon, a caravan and an Imperial base')]),
('p','**The Empire remembers.** The more you hurt it on Tatooine, the harder it looks for you. **TIE patrols** cross the sky too: on foot, they pass you by. In a ship, stay low and out of their sight, or fight. Nothing follows you to the Overworld.'),
('i',[('patrol.gif','An X-wing over the desert, seen by a TIE patrol: the fight begins')]),
('i',[('divider_green.png','')]),
('i',[('heading_endor.png','Endor')]),
('c','**A forest of giant trees, and the Ewoks who live in it.**'),
('i',[('endor_village.jpg','An Ewok hamlet on Endor: huts and bridges around the trunks of giant trees')]),
('p','Endor is on the star chart too, one jump of 40 litres away. You come out over a clearing. Nobody sells gas there, so bring enough for the way home.'),
('i',[('ewoks.png','The Ewoks: warriors, a slinger, a horn blower, the chief and the elder')]),
('l',['**The Ewoks.** A great village up in the trees, and six hamlets around it. They do not trust you at first. Bring them bread, berries, honey or fish, beat the Empire near them, and they start to trade. Their best friends pay 30% less.','**The Empire in the forest.** Six posts that call for help, an outpost, and a base dug into a hill. Take the base for 200 credits each, three crates and an empty AT-ST to drive away.','**A camp to win.** Beat the outpost down to its AT-ST, and it becomes an Ewok camp, with a bed for you and a basket that fills every day. The Empire tries once to take it back.','**The labour camp.** Wookiees in twelve cages, eight guards and a foreman. Take the key without a sound, or break the locks and wake everyone. Some of those you free fight at your side.','**The ruins of the Jedi.** An officer and four soldiers hold them. The walls hide Ancient Alloy, and it grows back.','**The Gorax.** A giant in its lair, with four Ewoks in its cages. Come with friends.']),
('i',[('endor_places.png','Six places of Endor: a hamlet by the stream, the evening fire, a watchtower, a speeder depot, the Imperial base and the labour camp')]),
('p','**The forest is alive.** Foxes, rabbits and wolves live in it, and Imperial convoys cross it by day with a sled of goods to take. If the Ewoks are your friends, a great AT-AT attacks from time to time. Three days after a fight, the Empire is back in its posts, its base and the labour camp, and the Gorax in its lair.'),
('i',[('endor_journal.jpg','The Journal, with its eight quests for Endor')]),
('i',[('divider_teal.png','')]),
('i',[('heading_ground.png','On the ground')]),
('c','**Two that hover, one that rolls, two that walk.**'),
('i',[('vehicles.jpg','Ski Speeder, AT-ST, Wheel Bike, AT-AT and speeder bike on the sand')]),
('i',[('vehicles_all.png','AT-AT, Ski Speeder, AT-ST, Wheel Bike and speeder bike')]),
('l',['**Speeder bike.** Hovers over sand, water and lava. Boost, hop and ram.','**Ski Speeder.** Skims the ground, then flies for a few seconds, with a twin cannon.','**Wheel Bike.** Rolls at full speed, or stands up on its legs.','**AT-ST.** Two seats, a twin cannon, a launcher and a stomp.','**AT-AT.** Eight seats, a rope to climb aboard, room for a speeder in its hold, and a stomp that raises the dust and shakes the ground. You can walk about inside, even as it moves.']),
('i',[('speeder.gif','The speeder bike over the desert')]),
('i',[('vehicle_workshop.png','Vehicle Workshop: 4 x 4 blocks, builds speeders, paint and tuning')]),
('i',[('divider_red.png','')]),
('i',[('heading_blasters.png','Blasters')]),
('c','**Twelve blasters of our own, and a workbench to make them yours.**'),
('i',[('blasters_all.png','The twelve blasters: E-11, DL-44, DLT-19, A280, DC-15A, E-5, SE-44C, RK-3, DC-17, EE-3, T-21 and Tusken cycler rifle')]),
('i',[('blasters_hand.png','In first person: the E-11 in your hands, the scope of the EE-3 and the DC-17 pistol')]),
('p','The **Blaster Workbench** builds them all. Come back with a blaster in your hand to change its sight, muzzle, stock, grip, laser, battery, paint and the colour of its bolts. You pay for a part once: take it off, and put it back for free.'),
('i',[('blaster_screen.png','The screen of the Blaster Workbench: an E-11 with a long scope and a new stock, its numbers and the materials it takes')]),
('l',['**Hear the difference.** Each of the twelve has its own shot.','**Aim.** Right click looks through the sight.','**Choose how you fire.** Single shots, bursts of three or automatic fire: each blaster has its own modes, and **G** goes from one to the next.','**Mind the heat.** You never reload. Every shot warms the blaster, and when it gets too hot, a hatch opens and vents steam. Press **R** to open it whenever you like. A Tibanna cartridge cools it twice as fast.','**Soldiers carry them too.** The E-11 for stormtroopers, the DC-15A for clones, the E-5 for battle droids and the cycler rifle for Tusken Raiders. The crates and the traders have them as well.','**Take their ammo.** Everyone who shoots at you can drop Tibanna cartridges.']),
('i',[('divider_violet.png','')]),
('i',[('heading_enemies.png','Enemies')]),
('c','**They advance, take cover, dodge and parry.**'),
('p','In the Overworld, they never appear on their own: you call them with creative eggs or commands. On Tatooine, the Empire, the Tusken Raiders and the wildlife are at home. On Endor, the Ewoks share the forest with the Empire. Guardians wait in the temples, and looters aboard the wreck of the mother ship.'),
('p','**They have enemies too.** The Empire fights the Jedi, the battle droids and the Wookiees, and the Jedi fight the battle droids. When two camps meet, watch, pick a side, or slip past.'),
('i',[('squad.jpg','An Imperial squad on a landing deck: shield bearer, grenadier, sniper, sergeant and stormtroopers')]),
('l',['**The Empire.** Stormtroopers and their sergeants, scouts, snowtroopers, officers, royal guards and seeker probes. Shield bearers, grenadiers and snipers work together.','**Old armies.** Clone troopers, Sith troopers, B1 and B2 battle droids.','**Locals.** Tusken Raiders, Jawas, Ewoks and Wookiees.','**Wildlife.** Banthas, dewbacks, eopies, womp rats and scurriers.']),
('i',[('krayt.jpg','A small figure with a blue saber before a krayt dragon in the dunes')]),
('p','**Giant creatures** are the boss fights of the mod: the **Nexu**, the **Acklay**, the **Reek**, the **krayt dragon**, the **Gorax** and the **Sarlacc**. The krayt dragon and the Sarlacc live on Tatooine, and the Gorax on Endor. The others come from creative eggs. Most of them fight to music of their own.'),
('i',[('creatures_all.png','Nexu, Acklay, Reek, krayt dragon, Gorax and Sarlacc')]),
('i',[('divider_teal.png','')]),
('i',[('heading_gear.png','Gear up')]),
('i',[('outfits.png','Jedi robe, desert gear and flight suit')]),
('l',['**Armour.** Beskar, plasteel, Jedi and Sith robes, Inquisitor and Kharrun armour, desert gear and flight suits. Against the guardians of the temples, beskar takes most of the blow, and cortosis shorts out their blade.','**Gadgets.** A jetpack, a grapple launcher, a snare launcher, sonars, and thermal detonators you throw with a right click.','**Melee weapons.** Force pike, shock baton, vibroblade, twin stingers, war staff, dune cleaver and shock gauntlets.','**Droids.** The Droid Fabricator builds your own. TUG-4 repairs and carries, PIP-2 scouts, lights the way and fetches items.','**Ores.** Kyber, beskar, cortosis, phrik and cryo crystal. A sonar finds the rich deposits, and a Drill Rig brings them up.','**Hull blocks.** Plates, floors, lights and consoles of the great ships, to build your own base. They have their own creative page, and you can craft them.']),
('i',[('divider_amber.png','')]),
('i',[('heading_start.png','Getting started')]),
('n',['Install the mod with Epic Fight and GeckoLib, on the client and on the server.','Mine **kyber ore** and craft a **Lightsaber Workshop**.','Build your hilt, set your crystal, then press **Y** to light your saber.','Craft a **Pathfinder** and follow it to a temple, then press **K** to open the Force tree and spend your points.','Craft a **Blaster Workbench** for a blaster, and Tibanna cartridges to cool it faster.','Craft a **Vehicle Workshop** for a speeder, then a **Ship Dry Dock** for a starship.']),
('h','Requirements'),
('t',['Mod','Version','Needed'],[['Minecraft and Forge','1.20.1, Forge 47.4.0 or newer','Yes'],[EF,'20.14 or newer (tested up to 20.15.5)','Yes'],[GL,'4.2 or newer','Yes'],['[playerAnimator](%splayeranimator)'%CF,'For Forge 1.20.1','Recommended, for finishing moves']]),
('h','Controls'),
('t',['Action','Key'],[['Light or turn off a saber','Y'],['Guard and deflect','Right click, saber lit'],['Force powers 1 to 4','Z X C V (W X C V on AZERTY)'],['Force tree','K'],['Fire and aim a blaster','Left click and right click'],['Vent the heat of a blaster, change its fire mode','R, G'],['Land a ship by itself','J']]),
('i',[('divider_blue.png','')]),
('i',[('heading_faq.png','Questions')]),
('p','**Does it work in multiplayer?** Yes. The server and every player need the same version, and change it at the same time.'),
('p','**Is there a Fabric version?** No. The mod is made for Forge 1.20.1.'),
('p','**Is there a story?** Not here. The story and its characters live in our other mod, Star Wars: Reborn. Tatooine and Endor are the same planets in both, with the same places.'),
('p','**Can I update a world I already play in?** Yes. Take the old file out of the `mods` folder before you put in the new one. A world from before version 2.18 is converted once: click **Convert and play**. A copy of it stays in the `old_worlds` folder, so keep a little more free disk space than the size of the world. After that, never open it with an older version.'),
('p','**Can I put it in my modpack?** Yes.'),
('p','**I found a bug.** Send us your `latest.log` and what you were doing.'),
('i',[('divider_violet.png','')]),
('h','Credits'),
('l',['Made by **ToJu Story Studio**.','Proportions studied on ["AT-ST (low-poly)"](https://skfb.ly/pyVqq) by ScurvyWoof, ["Star Wars: TIE/ln Fighter"](https://skfb.ly/oF7Cp) and ["Star Wars: TIE/in Interceptor"](https://skfb.ly/oFqoA) by Daniel, ["Imperial Shuttle"](https://skfb.ly/pRAuG) by Cristianolop, ["Slave 1 | low-poly fanart"](https://skfb.ly/ono7q) by randaloth and ["Millenium Falcon"](https://skfb.ly/o99YE) by jay2307, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Rebuilt with cubes and new textures for Minecraft.','AT-AT rebuilt with cubes after [a model](https://skfb.ly/6RZt6) by gazthing, licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).','Thanks to the teams behind Epic Fight and GeckoLib.']),
('p','*A free fan project. Not affiliated with or endorsed by Lucasfilm Ltd. or Disney. Star Wars is a trademark of Lucasfilm Ltd. Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.*'),
('p','*We used AI for the workbench interface, the K menu, and the voices of the droids, stormtroopers, etc. The animations mostly come from us, Epic Fight and Adobe Mixamo. The 3D models come from Sketchfab, and we reshaped them in Blockbench.*'),
]
def inl(s):
    s=html.escape(s,quote=False); s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s); s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2" target="_blank" rel="noopener">\1</a>',s); s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s); return re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<em>\1</em>',s)
def dim(f): return Image.open(I+f).size
COLUMN=836                                                     # the width of a CurseForge description
def fit(f):
    w,h=dim(f); k=COLUMN/1250 if not f.startswith('badge') and not f.endswith('.gif') else 1.0; return round(w*k),round(h*k)
def to_html(pre='images/',lazy=False,size=dim):
    o=[]; k=0
    for b in B:
        t=b[0]
        if t=='i': k+=1; o.append('<p style="text-align:center">'+' '.join('<img src="%s%s" alt="%s" width="%d" height="%d"%s>'%(pre,f,html.escape(a,quote=True),*size(f),' loading="lazy"' if lazy and k>5 else '') for f,a in b[1])+'</p>')
        elif t=='c': o.append('<p style="text-align:center">'+inl(b[1])+'</p>')
        elif t=='p': o.append('<p>'+inl(b[1])+'</p>')
        elif t=='h': o.append('<h2>'+inl(b[1])+'</h2>')
        elif t in 'ln': g='ul' if t=='l' else 'ol'; o.append('<%s>\n'%g+'\n'.join('<li>'+inl(x)+'</li>' for x in b[1])+'\n</%s>'%g)
        elif t=='t': o.append('<table>\n<thead><tr>'+''.join('<th>'+inl(x)+'</th>' for x in b[1])+'</tr></thead>\n<tbody>\n'+'\n'.join('<tr>'+''.join('<td>'+inl(x)+'</td>' for x in r)+'</tr>' for r in b[2])+'\n</tbody>\n</table>')
    return '\n\n'.join(o)
def to_md():
    o=[]
    for b in B:
        t=b[0]
        if t=='i': o.append(' '.join('![%s](images/%s)'%(a,f) for f,a in b[1]))
        elif t in 'cp': o.append(b[1])
        elif t=='h': o.append('## '+b[1])
        elif t=='l': o.append('\n'.join('- '+x for x in b[1]))
        elif t=='n': o.append('\n'.join('%d. %s'%(i+1,x) for i,x in enumerate(b[1])))
        elif t=='t': o.append('| '+' | '.join(b[1])+' |\n| '+' | '.join('---' for _ in b[1])+' |\n'+'\n'.join('| '+' | '.join(r)+' |' for r in b[2]))
    return '\n\n'.join(o)+'\n'
def banner():
    """dusk in big squares behind the name"""
    q=10; w,h=170,26; im=Image.new('RGB',(w,h)); d=ImageDraw.Draw(im)
    for y,c in enumerate(((64,38,86),(92,52,104),(140,66,100),(188,88,88),(224,122,78),(240,154,88))): d.rectangle((0,y*4,w,h),fill=c)
    r=random.Random(7)
    for _ in range(26): im.putpixel((r.randrange(w),r.randrange(8)),(255,236,214))
    d.rectangle((128,3,137,12),fill=(255,226,176)); d.rectangle((126,5,139,10),fill=(255,226,176))
    for base,amp,c,s in ((17,5,(168,70,66),3),(20,4,(128,48,54),8),(23,2,(84,32,48),5)):
        r=random.Random(s); x=0
        while x<w: n=r.randint(4,11); d.rectangle((x,base-r.randint(0,amp),x+n,h),fill=c); x+=n
    im.resize((w*q,h*q),0).save(I+'banner.png')
banner()
open(P+'page.md','w').write(to_md()); open(P+'page_curseforge.html','w').write(to_html(pre=os.environ.get('IMAGES','images/'),size=fit)+'\n'); open(P+'summary.txt','w').write(SUMMARY+'\n')
T=open('/home/user/w/page/preview.html').read(); open(P+'index.html','w').write(T.replace('{{ARTICLE}}',to_html(lazy=True)).replace('{{SUMMARY}}',SUMMARY))
print(sum(os.path.getsize(I+f) for f in os.listdir(I))//1024,'KB',len(os.listdir(I)),'images')
