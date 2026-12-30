import type { Dict, DmgType, FrameDef, PartDef, Slot } from '../core/types';
export const kv = (s: string): Dict => Object.fromEntries((s || '').split(' ').filter(Boolean).map(p => { const m = p.match(/^([a-z_0-9]+?)([+\-*=:]?-?[\d.]+)$/i)!; return [m[1], +m[2].replace(/^[+=:*]/, '')]; }));
export const SLOTS: { id: Slot; name: string }[] = [{ id: 'barrel', name: 'Barrel' }, { id: 'receiver', name: 'Receiver' }, { id: 'stock', name: 'Stock' }, { id: 'optic', name: 'Optic' }, { id: 'magazine', name: 'Magazine' }, { id: 'core', name: 'Power core' }, { id: 'cooling', name: 'Cooling' }, { id: 'targeting', name: 'Targeting' }, { id: 'special', name: 'Attachment' }];
const CLS: Dict<Slot[]> = { rifle: ['barrel', 'receiver', 'stock', 'optic', 'magazine', 'targeting', 'special'], pistol: ['barrel', 'receiver', 'stock', 'optic', 'magazine', 'special'], shotgun: ['barrel', 'receiver', 'stock', 'optic', 'magazine', 'special'], bow: ['receiver', 'optic', 'targeting', 'special'], melee: ['stock', 'core', 'special'], launcher: ['barrel', 'receiver', 'stock', 'optic', 'magazine', 'targeting', 'special'], energy: ['barrel', 'receiver', 'stock', 'optic', 'magazine', 'core', 'cooling', 'targeting', 'special'] };
const SPECIALS: Dict<string> = { shoes_off: 'Kicks twice: every third shot throws a second, larger blast', the_adapter: 'Cycles to whichever damage type the target hates most', fumble_recovery: 'Disabled machines have a 35% chance to drop double salvage', thursday_mom: 'Terrifies machines: light units run, everything else slows', lawn_ornament: 'Shots plant a pink decoy that machines cannot ignore', good_neighbor: 'Pierces everything in line and heals nearby allies per hit' };
//id|name|tier|cls|type|ammo|dmg|rate|acc|recoil|crit|pen|range|reload|cap|heat|energy|dur|noise|weight|salv|proj|extras|cost|hours|evolves|desc
export const FRAMES: FrameDef[] = `hunting_rifle|Hunting Rifle|1|rifle|ballistic|ammo_light|46|1|88|34|12|14|30|2.2|5|0|0|90|60|8|80|1500||scrap=8 steel=3|4|pneumatic_rifle precision_rifle|Grandpa's. Shoots straight, kicks a little, tells stories.
revolver|Revolver|1|pistol|ballistic|ammo_light|30|2.2|74|30|10|8|18|2|6|0|0|85|55|3|80|1100||scrap=5 steel=3|3|nail_launcher heavy_revolver|Six opinions, quickly delivered.
shotgun|Shotgun|1|shotgun|ballistic|ammo_shell|12|1.05|58|52|6|4|13|2.8|5|0|0|90|78|8|45|1000|pellets=7|scrap=8 steel=4|4|scrap_launcher tactical_shotgun|Settles arguments. Ruins salvage.
hunting_bow|Hunting Bow|1|bow|kinetic|ammo_bolt|52|.85|84|6|18|12|22|.7|1|0|0|70|8|4|95|900||scrap=4 plastic=3|3|salvaged_crossbow shock_bow|Nearly silent. The wolves hate it.
baseball_bat|Baseball Bat|1|melee|kinetic||58|1.5|100|0|15|6|2.4|0|0|0|0|110|18|3|70|0||scrap=4|2|baseball_bat|Louisville's answer to the machine question.
scrap_launcher|Scrap Launcher|2|launcher|kinetic|ammo_scrap|85|.75|62|58|5|18|18|2.6|4|0|0|80|80|16|35|760|splash=55|scrap=24 steel=8 motor=1|8|tactical_shotgun emp_launcher|Fires whatever you feed it. Mostly doorknobs.
pneumatic_rifle|Pneumatic Rifle|2|rifle|kinetic|ammo_scrap|50|1.5|80|18|10|20|26|2|8|0|0|85|26|10|85|1200||scrap=16 steel=6 rubber=4|7|precision_rifle magnetic_rifle|Quiet as a sneeze, hits like a filing cabinet.
nail_launcher|Industrial Nail Launcher|2|launcher|ballistic|ammo_scrap|17|7|64|14|6|10|16|2.4|40|0|0|75|58|9|60|1100||scrap=18 steel=6 motor=2|7|laser_repeater auto|OSHA has questions.
salvaged_crossbow|Salvaged Crossbow|2|bow|kinetic|ammo_bolt|92|.6|88|10|20|28|26|1.5|1|0|0|80|12|7|95|1100||scrap=14 steel=6 rubber=2|7|enhanced_crossbow shock_bow|Built from a leaf spring and spite.
precision_rifle|Precision Rifle|3|rifle|ballistic|ammo_heavy|112|.8|96|42|24|36|44|2.6|5|0|0|95|74|12|82|2100||steel=14 aluminum=6 optic=1|12|magnetic_rifle railgun|For taking one specific bolt out of one specific knee.
tactical_shotgun|Tactical Shotgun|3|shotgun|ballistic|ammo_shell|17|2|62|46|7|8|14|2.6|8|0|0|95|82|9|45|1050|pellets=8|steel=14 aluminum=5 servo=1|11|arc_shotgun|A door that opens other doors.
enhanced_crossbow|Enhanced Crossbow|3|bow|kinetic|ammo_bolt|150|.75|92|10|28|44|32|1.3|1|0|0|90|14|8|95|1500||steel=8 aluminum=8 servo=2|11|shock_bow|Compound limbs, zero apologies.
heavy_revolver|Heavy Revolver|3|pistol|ballistic|ammo_heavy|84|1.6|80|56|22|30|22|2.3|6|0|0|95|84|5|68|1500||steel=12 titanium=1|10|pulse_cannon laser_repeater|Loud enough to be heard in other decades.
magnetic_rifle|Magnetic Rifle|4|rifle|kinetic|ammo_scrap|128|1.5|93|20|18|55|42|2.2|10|6|1|85|34|13|82|2600||copper=12 circuit=6 servo=3 power_core=1|18|railgun gravity_cannon|Coils from a crane, slugs from a junk drawer.
arc_shotgun|Arc Shotgun|4|shotgun|electrical|cells|21|1.7|66|24|8|20|13|2.4|10|10|1|80|66|11|78|1200|pellets=8 chain=1|copper=10 circuit=6 battery=2 capacitor=0|17|chain_lightning plasma_rifle|Lightning, by the fistful.
emp_launcher|EMP Launcher|4|launcher|emp|cells|75|.8|76|26|2|40|24|2.8|4|14|2|80|38|14|100|780|splash=120|copper=8 circuit=8 sensor=2 battery=3|17|ion_launcher singularity_launcher|Puts them to sleep with every part intact.
shock_bow|Shock Bow|4|bow|electrical|ammo_bolt|175|.85|92|8|26|35|34|1.1|1|0|0|85|12|8|100|1700|chain=1|aluminum=8 copper=8 battery=2 circuit=3|16|chain_lightning|Quiet, then very suddenly not.
plasma_rifle|Plasma Rifle|5|energy|plasma|cells|78|3.2|84|14|12|45|28|2.4|24|7|1|75|62|13|50|1250|splash=30|titanium=6 circuit=10 power_core=1 optic=2|26|gravity_cannon railgun|Melts armor, asphalt and most of the salvage.
pulse_cannon|Pulse Cannon|5|energy|kinetic|cells|210|.9|76|60|6|60|22|3|6|18|3|85|92|20|58|1000|splash=90 pull=-160|titanium=8 hydraulic=3 power_core=1 motor=4|28|gravity_cannon singularity_launcher|Moves things that did not plan to move.
laser_repeater|Laser Repeater|5|energy|thermal|cells|30|9|94|4|16|24|36|2.2|80|3.2|.35|70|44|11|72|3200||titanium=4 optic=4 processor=2 power_core=1|26|railgun|A very fast flashlight with intentions.
ion_launcher|Ion Launcher|5|energy|emp|cells|150|1.1|82|18|4|60|28|2.6|8|11|2|75|40|14|100|950|splash=110 chain=2|copper=10 processor=2 power_core=1 sensor=4|27|chain_lightning singularity_launcher|Clean shutdowns, neighborhood-wide.
railgun|Railgun|6|energy|kinetic|cells|520|.55|99|70|30|95|60|3|3|30|5|70|98|18|55|6000|pierce=4|titanium=12 power_core=2 processor=3 rare_component=1|44|railgun|Edits the horizon.
gravity_cannon|Gravity Cannon|6|energy|experimental|cells|260|.9|82|30|8|70|26|3|5|22|5|65|50|19|88|700|splash=130 pull=260|titanium=10 power_core=2 servo=6 rare_component=1|44|gravity_cannon|Gathers them up like laundry.
chain_lightning|Chain Lightning Rifle|6|energy|electrical|cells|130|3|92|8|14|45|28|2.6|24|8|1.4|65|64|14|80|4000|chain=4|copper=16 power_core=2 processor=2 rare_component=1|42|chain_lightning|One of them gets hit. All of them get the message.
singularity_launcher|Singularity Launcher|6|energy|experimental|cells|680|.3|80|80|5|90|28|4.2|2|45|10|60|88|24|20|520|splash=200 pull=420|titanium=14 power_core=3 processor=4 rare_component=2|50|singularity_launcher|Leaves nothing. Including the salvage.
shoes_off|Shoes Off|7|shotgun|plasma|cells|52|2|72|34|16|60|18|2|12|9|1|120|70|12|80|1300|pellets=9 splash=20|titanium=10 power_core=2 rare_component=2 rubber=10|40|shoes_off|Rybot's house rule, enforced at range.
the_adapter|The Adapter|7|energy|electrical|cells|150|3.4|95|10|20|65|38|2|30|6|1|120|46|12|92|3000||processor=5 power_core=2 rare_component=2 copper=16|44|the_adapter|HDMI to anything. Yes, anything.
fumble_recovery|Fumble Recovery|7|launcher|emp|cells|320|1.1|86|30|8|80|30|2.2|6|12|2|120|48|15|100|1100|splash=140|titanium=10 sensor=6 power_core=2 rare_component=2|44|fumble_recovery|He has been designing this since a playoff game he will not discuss.
thursday_mom|Thursday Mom|7|energy|kinetic|cells|240|1.6|84|26|10|70|26|2.2|10|10|2|120|99|18|85|1100|splash=110 pull=-240|hydraulic=6 power_core=2 rare_component=2 steel=20|44|thursday_mom|She might be coming over.
lawn_ornament|Lawn Ornament|7|rifle|corrosive|cells|210|1.6|94|12|24|75|44|2|12|5|1|120|20|11|90|2600||titanium=8 optic=4 power_core=2 rare_component=2|42|lawn_ornament|Tasteful. Pink. Lethal.
good_neighbor|Good Neighbor|7|energy|experimental|cells|640|.9|98|50|32|100|60|2.4|6|18|4|140|60|17|85|6000|pierce=8|titanium=16 power_core=4 processor=5 rare_component=4|60|good_neighbor|The last one he made. He signed it.`.split('\n').map(l => {
  const p = l.split('|'); const n = p.slice(6, 21).map(Number); const x = kv(p[22].replace(/=/g, '')); const cost = kv(p[23].replace(/=/g, '')); delete cost.capacitor;
  return { id: p[0], name: p[1], tier: +p[2], cls: p[3], dmgType: p[4] as DmgType, ammo: p[5], dmg: n[0], rate: n[1], acc: n[2], recoil: n[3], crit: n[4], pen: n[5], range: n[6], reload: n[7], cap: n[8], heat: n[9], energy: n[10], dur: n[11], noise: n[12], weight: n[13], salv: n[14], proj: +p[21], pellets: x.pellets || 1, splash: x.splash || 0, chain: x.chain || 0, pull: x.pull || 0, charge: x.pierce || 0, cost, hours: +p[24], evolves: p[25].split(' ').filter(e => e !== 'auto' && e !== p[0]), desc: p[26], special: SPECIALS[p[0]], slots: CLS[p[3]] } as FrameDef;
});
export const FRAME: Record<string, FrameDef> = Object.fromEntries(FRAMES.map(f => [f.id, f]));
FRAME.nail_launcher.evolves = ['tactical_shotgun', 'laser_repeater'];
export const TIERS = ['', 'Scavenged', 'Improvised', 'Modified', 'Hybrid', 'Machine technology', 'Experimental', 'Legendary'];
/** Evolving into a Rybot legendary is always possible from tier 5+ once he has drawn it up. */
export const LEGENDS = FRAMES.filter(f => f.tier === 7).map(f => f.id);
//id|name|slot|tier|mods (percent change)|cost|hours|extra|desc     extra: type=emp fx=burn cls=...
export const PARTS: PartDef[] = `long_barrel|Long Barrel|barrel|1|range+30 acc+8 weight+15 reload+5|steel+5|3||More barrel, more reach.
heavy_barrel|Heavy Barrel|barrel|2|dmg+16 recoil-12 weight+30 rate-8|steel+9|4||Thick, slow and convincing.
choked_barrel|Choked Barrel|barrel|2|acc+18 range+15 dmg-4|steel+4 copper+1|3||Keeps the family together.
suppressed_barrel|Suppressed Barrel|barrel|2|noise-55 dmg-8 range-6|steel+5 rubber+3|4||An oil filter with a dream.
rifled_liner|Rifled Liner|barrel|3|pen+25 crit+15 dur-10|steel+4 titanium+1|5||Teaches the bullet to spin.
coil_barrel|Coil Barrel|barrel|4|dmg+22 range+15 heat+20 energy+10|copper+9 circuit+3|8||Magnets do the pushing.
vented_barrel|Vented Barrel|barrel|2|heat-22 rate+10 noise+18|steel+5|3||Let it breathe. Let it scream.
tuned_receiver|Tuned Receiver|receiver|1|rate+12 dur-6|steel+3 scrap+4|3||Filed, polished, sworn at.
heavy_receiver|Heavy Receiver|receiver|2|dmg+18 rate-10 recoil+12 dur+15|steel+8|4||For people who mean it.
auto_receiver|Automatic Receiver|receiver|3|rate+45 dmg-18 recoil+22 heat+15 noise+8|steel+6 servo+1 motor+1|7||Hold to disagree.
servo_receiver|Servo Receiver|receiver|3|reload-28 rate+8 energy+8|servo+3 circuit+2|6||It loads itself. It also hums.
machine_receiver|Machine Receiver|receiver|5|dmg+20 rate+15 crit+12 dur-15 heat+15|processor+2 servo+3 titanium+2|12||Pulled out of something that wanted you dead.
padded_stock|Padded Stock|stock|1|recoil-22 weight+6|rubber+3 plastic+2|2||Couch cushion technology.
skeleton_stock|Skeleton Stock|stock|2|weight-24 reload-8 recoil+8|aluminum+4|3||Less gun, same attitude.
gyro_stock|Gyro Stock|stock|4|recoil-45 acc+12 energy+5|servo+2 sensor+1 aluminum+3|8||Stays level even when you are not.
counterweight_stock|Counterweight Stock|stock|2|recoil-32 weight+30 acc+5|steel+7|3||Half of a dumbbell.
red_dot|Red Dot Sight|optic|1|acc+8 crit+10|glass+2 battery+1|2||Put the dot on the problem.
deer_scope|Deer Scope|optic|2|range+25 acc+14 crit+15 rate-6|optic+1 aluminum+2|4||The deer were very expensive.
thermal_optic|Thermal Optic|optic|3|acc+8 crit+22 energy+4|optic+2 sensor+2|7|fx=thermal|Sees machines through fog and dark.
crow_eye|Crow Eye|optic|4|crit+35 acc+12 noise-5|optic+2 processor+1|8|fx=weakspot|Blinks sometimes. Highlights weak parts.
predictive_optic|Predictive Optic|optic|5|acc+22 crit+30 rate+6 energy+8|optic+3 processor+2|12|fx=lead|Shows you where they will be sorry.
extended_mag|Extended Magazine|magazine|1|cap+50 reload+10 weight+8|steel+3 scrap+4|2||Longer conversations.
speed_loader|Speed Loader|magazine|1|reload-25|steel+2 rubber+1|2||Practice in the car.
drum_mag|Drum Magazine|magazine|3|cap+130 reload+35 weight+22|steel+7 motor+1|5||Bring the whole box.
hopper_feed|Hopper Feed|magazine|3|cap+80 reload+12 salv-6 dur-8|scrap+14 motor+1|5||Pour in junk. Pull trigger.
capacitor_bank|Capacitor Bank|magazine|4|cap+60 energy-22 reload-8|battery+3 copper+5 circuit+2|8|cls=energy,shotgun,launcher|Sips instead of gulps.
tractor_battery|Tractor Battery|core|2|dmg+8 energy-10 weight+28|battery+3|3||Starts every morning.
hound_core|Hound Core|core|4|dmg+22 heat+14|power_core+1 circuit+2|8||Still growls.
capacitor_core|Capacitor Core|core|4|rate+18 energy+12 cap+20|power_core+1 battery+3|8||All at once, please.
titan_core|Titan Core|core|5|dmg+42 heat+28 weight+25 energy+20|power_core+2 titanium+3|14||Out of a mining machine the size of a church.
quantum_core|Quantum Core|core|6|dmg+48 crit+25 energy-15 dur-20|power_core+2 rare_component+1|18|fx=quantum|Has not decided which universe it is in.
radiator_fins|Radiator Fins|cooling|3|heat-30 weight+10|copper+5 aluminum+3|4||Borrowed from the car. Sorry.
fan_shroud|Fan Shroud|cooling|3|heat-24 noise+10 rate+5|motor+2 plastic+4|4||Gaming PC energy.
coolant_loop|Coolant Loop|cooling|4|heat-48 weight+14 dur-5|copper+6 rubber+4 motor+1|7||Do not drink it. Greg.
cryo_jacket|Cryo Jacket|cooling|5|heat-70 dur-10 energy+8|titanium+3 hydraulic+2 copper+4|12||Frost on the outside, plasma on the inside.
laser_pointer|Laser Pointer|targeting|1|acc+10|battery+1 glass+1|2||Also entertains robot cats.
tracking_module|Tracking Module|targeting|3|acc+14 crit+8 energy+4|sensor+2 circuit+2|7|fx=homing|Shots lean toward machines.
component_analyzer|Component Analyzer|targeting|4|salv+14 crit+10 rate-4|sensor+3 processor+1|8|fx=analyze|Knows what is worth keeping.
swarm_link|Swarm Link|targeting|5|rate+12 acc+10 energy+10|processor+2 sensor+3 circuit+4|12|fx=swarm|Talks to your turrets and drones about you.
emp_coil|EMP Coil|special|3|salv+18 dmg-10 heat+8|copper+7 circuit+3|7|fx=emp|Every hit adds shutdown charge.
salvage_tagger|Salvage Tagger|special|2|salv+20 dmg-4|scrap+6 sensor+1|4||Hits marked parts politely.
arc_prongs|Arc Prongs|special|4|dmg+6 energy+8|copper+6 battery+2|8|fx=arc|Hits jump to one more machine.
incendiary_feed|Incendiary Feed|special|3|dmg+10 salv-14 heat+12|fuel+3 copper+2|6|fx=burn|Adds burning. Subtracts salvage.
corrosive_injector|Corrosive Injector|special|4|pen+30 salv-10|plastic+6 battery+2 glass+3|8|fx=corrode|Armor becomes soup.
recoil_compensator|Recoil Compensator|special|2|recoil-28 noise+15 acc+4|steel+5|3||Sends the kick to everyone nearby.
bayonet|Bayonet|special|1|weight+4 dmg+2|steel+3|1|fx=melee|For when they come to you.
foam_finger|Foam Finger|special|1|crit+6 noise+6|plastic+2 rubber+1|1|fx=morale|Number one. +morale for whoever carries it.`.split('\n').map(l => {
  const [id, name, slot, tier, mods, cost, hours, extra, desc] = l.split('|'); const ex = Object.fromEntries(extra.split(' ').filter(Boolean).map(e => e.split('=')));
  return { id, name, slot: slot as Slot, tier: +tier, mods: kv(mods), cost: kv(cost), hours: +hours, desc, fx: ex.fx, classes: ex.cls?.split(',') };
});
export const PARTDEF: Record<string, PartDef> = Object.fromEntries(PARTS.map(p => [p.id, p]));
export const QUALITY = ['Crude', 'Standard', 'Fine', 'Superb', 'Machine-grade']; export const QMUL = [.6, 1, 1.25, 1.5, 1.85];
export const PAINTS: Dict<{ name: string; tint: string }> = { none: { name: 'Bare', tint: '' }, rust: { name: 'Rust', tint: 'sepia(.6) saturate(1.7) hue-rotate(-18deg)' }, midnight: { name: 'Midnight', tint: 'brightness(.72) saturate(1.2) hue-rotate(190deg)' }, blackgold: { name: 'Black & gold', tint: 'contrast(1.35) sepia(.45) brightness(.85) saturate(1.8)' }, arctic: { name: 'Arctic', tint: 'grayscale(.75) brightness(1.35)' }, flamingo: { name: 'Flamingo', tint: 'sepia(.6) hue-rotate(290deg) saturate(2.4)' }, forest: { name: 'Forest', tint: 'sepia(.5) hue-rotate(55deg) saturate(1.5) brightness(.9)' } };
export const DMG_COLORS: Record<DmgType, number> = { ballistic: 0xffd38a, electrical: 0x7fd8ff, thermal: 0xff5a2a, emp: 0x54f0ff, plasma: 0x6dffd0, corrosive: 0xa8ff4a, kinetic: 0xe8e2d0, experimental: 0xc07bff };
export const AMMO_RECIPES: { id: string; n: number; cost: Dict; hours: number; ws: number }[] = [{ id: 'ammo_light', n: 24, cost: { scrap: 3, copper: 1 }, hours: 1, ws: 1 }, { id: 'ammo_shell', n: 12, cost: { scrap: 3, plastic: 2 }, hours: 1, ws: 1 }, { id: 'ammo_bolt', n: 8, cost: { scrap: 2, plastic: 1 }, hours: 1, ws: 1 }, { id: 'ammo_scrap', n: 30, cost: { scrap: 4 }, hours: .5, ws: 1 }, { id: 'ammo_heavy', n: 14, cost: { steel: 2, copper: 1 }, hours: 1.5, ws: 2 }, { id: 'cells', n: 20, cost: { battery: 1, copper: 1 }, hours: 1.5, ws: 3 }];
export const ITEM_RECIPES: { id: string; name: string; give: Dict; cost: Dict; hours: number; ws: number; d: string }[] = [
  { id: 'bandages', name: 'Bandages', give: { bandages: 4 }, cost: { plastic: 2, water: 2 }, hours: .5, ws: 1, d: 'Clean enough.' }, { id: 'medicine', name: 'Field medicine', give: { medicine: 2 }, cost: { water: 4, glass: 1, plastic: 2 }, hours: 3, ws: 3, d: 'Tastes like the label looks.' }, { id: 'boil', name: 'Boil water', give: { water: 12 }, cost: { dirty_water: 14 }, hours: 1, ws: 1, d: 'Twelve quarts, minus the frogs.' }, { id: 'biofuel', name: 'Fryer-oil biofuel', give: { fuel: 3 }, cost: { food: 14, plastic: 2 }, hours: 4, ws: 2, d: 'The car will smell like onion rings.' },
  { id: 'smelt', name: 'Smelt steel', give: { steel: 5 }, cost: { scrap: 12 }, hours: 2, ws: 2, d: 'Junk in, girders out.' }, { id: 'emp_charge', name: 'EMP charges', give: { i_emp: 2 }, cost: { battery: 1, copper: 2, circuit: 1 }, hours: 2, ws: 2, d: 'Throwable off switch for hunts and nights.' }, { id: 'decoy', name: 'Decoy radio', give: { i_decoy: 2 }, cost: { battery: 1, plastic: 2 }, hours: 1, ws: 1, d: 'Plays smooth jazz. Machines investigate.' }, { id: 'medpen', name: 'Stim pens', give: { i_stim: 2 }, cost: { medicine: 1, plastic: 1 }, hours: 1, ws: 2, d: 'Heals 45 in the field.' }, { id: 'firecracker', name: 'Pipe charges', give: { i_bomb: 2 }, cost: { scrap: 4, fuel: 1 }, hours: 1, ws: 1, d: 'Subtlety, declined.' }, { id: 'battery', name: 'Rebuild battery', give: { battery: 1 }, cost: { copper: 2, plastic: 2, scrap: 2 }, hours: 2, ws: 3, d: 'Mostly holds a charge.' },
];
export const GADGETS: Dict<{ name: string; d: string }> = { i_emp: { name: 'EMP charge', d: 'Shuts down machines in a wide ring' }, i_decoy: { name: 'Decoy radio', d: 'Draws machines to it' }, i_stim: { name: 'Stim pen', d: 'Heals 45' }, i_bomb: { name: 'Pipe charge', d: 'Loud, wide damage' } };
export const WORKSHOP: { lv: number; name: string; cost: Dict; hours: number; tier: number; d: string }[] = [
  { lv: 1, name: 'Basic toolbox', cost: {}, hours: 0, tier: 2, d: 'Tier 1-2 weapons, ammo, simple parts' }, { lv: 2, name: 'Mechanical workbench', cost: { steel: 10, scrap: 24, motor: 1 }, hours: 6, tier: 3, d: 'Tier 3 weapons, heavy ammo, vehicle armor' }, { lv: 3, name: 'Electronics station', cost: { circuit: 6, copper: 8, battery: 2, glass: 3 }, hours: 9, tier: 4, d: 'Hybrid weapons, energy cells, solar' }, { lv: 4, name: 'Advanced fabrication bench', cost: { servo: 5, motor: 4, titanium: 2, circuit: 8 }, hours: 14, tier: 5, d: 'Machine technology weapons, drones' }, { lv: 5, name: 'Machine technology lab', cost: { processor: 4, sensor: 5, power_core: 1, titanium: 5 }, hours: 20, tier: 6, d: 'Experimental weapons' }, { lv: 6, name: 'Experimental fabricator', cost: { power_core: 3, processor: 6, rare_component: 2, titanium: 8 }, hours: 30, tier: 7, d: "Rybot's own designs" },
];
export const RESEARCH: { id: string; name: string; cost: number; ws: number; req?: string; d: string; bp?: string[] }[] = [
  { id: 'ballistics', name: 'Ballistics', cost: 30, ws: 1, d: 'Blueprints: precision rifle, tactical shotgun, heavy revolver', bp: ['precision_rifle', 'tactical_shotgun', 'heavy_revolver', 'enhanced_crossbow'] }, { id: 'recycling', name: 'Better recycling', cost: 25, ws: 1, d: 'Dismantling returns 25% more', }, { id: 'field_med', name: 'Field medicine', cost: 30, ws: 1, d: 'Healing +30%, everyone recovers faster' }, { id: 'quiet_running', name: 'Quiet running', cost: 35, ws: 1, d: 'Vehicle noise -30%' }, { id: 'optics', name: 'Salvaged optics', cost: 40, ws: 2, d: 'Blueprints: thermal optic, crow eye, tracking module', bp: ['thermal_optic', 'crow_eye', 'tracking_module', 'component_analyzer'] },
  { id: 'magnetics', name: 'Magnetics', cost: 70, ws: 3, req: 'ballistics', d: 'Blueprints: magnetic rifle, coil barrel, gyro stock', bp: ['magnetic_rifle', 'coil_barrel', 'gyro_stock'] }, { id: 'arcs', name: 'Arc discharge', cost: 70, ws: 3, d: 'Blueprints: arc shotgun, shock bow, arc prongs', bp: ['arc_shotgun', 'shock_bow', 'arc_prongs', 'capacitor_bank'] }, { id: 'shutdown', name: 'Clean shutdown', cost: 75, ws: 3, d: 'Blueprints: EMP launcher, EMP coil. +10% salvage quality', bp: ['emp_launcher', 'emp_coil'] }, { id: 'thermals', name: 'Thermal control', cost: 80, ws: 3, d: 'Blueprints: all cooling systems', bp: ['radiator_fins', 'fan_shroud', 'coolant_loop', 'cryo_jacket'] }, { id: 'cores', name: 'Core transplant', cost: 100, ws: 4, d: 'Blueprints: hound, capacitor and titan cores', bp: ['hound_core', 'capacitor_core', 'titan_core', 'machine_receiver'] },
  { id: 'plasma', name: 'Contained plasma', cost: 130, ws: 4, req: 'cores', d: 'Blueprints: plasma rifle, pulse cannon', bp: ['plasma_rifle', 'pulse_cannon'] }, { id: 'coherent', name: 'Coherent light', cost: 130, ws: 4, req: 'optics', d: 'Blueprints: laser repeater, ion launcher, predictive optic', bp: ['laser_repeater', 'ion_launcher', 'predictive_optic', 'swarm_link'] }, { id: 'rail', name: 'Rail physics', cost: 220, ws: 5, req: 'magnetics', d: 'Blueprint: railgun', bp: ['railgun'] }, { id: 'storm', name: 'Bottled storm', cost: 220, ws: 5, req: 'arcs', d: 'Blueprint: chain lightning rifle', bp: ['chain_lightning'] }, { id: 'gravity', name: 'Rude gravity', cost: 280, ws: 5, req: 'plasma', d: 'Blueprints: gravity cannon, singularity launcher, quantum core', bp: ['gravity_cannon', 'singularity_launcher', 'quantum_core'] }, { id: 'machine_speech', name: 'Machine speech', cost: 90, ws: 3, d: 'Recruit damaged machines. Allies +20%' }, { id: 'homeowners', name: 'Reading the bylaws', cost: 160, ws: 4, req: 'machine_speech', d: 'Understand how the H.O.A. thinks. Alert rises 25% slower' },
];
