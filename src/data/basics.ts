import type { AttrId, Dict, DifficultyMods } from '../core/types';
export interface ResDef { id: string; name: string; w: number; v: number; cat: 'supply' | 'ammo' | 'metal' | 'material' | 'tech' | 'money'; rar: number; unit?: string }
const R = (s: string): ResDef[] => s.trim().split('\n').map(l => { const [id, name, w, v, cat, rar, unit] = l.split('|'); return { id, name, w: +w, v: +v, cat: cat as ResDef['cat'], rar: +rar, unit }; });
export const RESOURCES = R(`food|Food|1|2|supply|1|lb
water|Clean water|2|2|supply|1|qt
dirty_water|Dirty water|2|.3|supply|1|qt
fuel|Fuel cans|6|5|supply|2|gal
medicine|Medicine|.3|14|supply|3|dose
bandages|Bandages|.2|5|supply|2|
ammo_light|Pistol & rifle rounds|.03|.7|ammo|1|
ammo_heavy|Heavy rounds|.08|1.6|ammo|2|
ammo_shell|Shells|.1|1.2|ammo|1|
ammo_bolt|Bolts & arrows|.12|1|ammo|1|
ammo_scrap|Scrap slugs|.3|.6|ammo|1|
cells|Energy cells|.15|3|ammo|3|
scrap|Scrap metal|3|1|metal|1|
steel|Steel|3|3|metal|1|
aluminum|Aluminum|1.2|3|metal|2|
copper|Copper|1.5|4|metal|2|
titanium|Titanium|2|12|metal|4|
rubber|Rubber|1.5|3|material|1|
plastic|Plastic|.6|2|material|1|
glass|Glass|1|2|material|1|
battery|Batteries|2.5|8|tech|2|
circuit|Circuits|.3|8|tech|2|
sensor|Sensors|.5|12|tech|2|
processor|Processors|.2|24|tech|3|
motor|Motors|4|9|tech|2|
servo|Servos|1.5|10|tech|2|
hydraulic|Hydraulics|5|11|tech|3|
optic|Optics|.6|16|tech|3|
power_core|Power cores|6|45|tech|4|
rare_component|Rare machine components|1|80|tech|5|
scrip|Scrip|0|1|money|1|`);
export const RES: Record<string, ResDef> = Object.fromEntries(RESOURCES.map(r => [r.id, r]));
export const RARITY = ['', 'Common', 'Uncommon', 'Scarce', 'Rare', 'Exotic'];

export interface ProfDef { id: string; name: string; attr: Partial<Record<AttrId, number>>; road: string; base: string; fx: Dict; kit: Dict }
const P = (s: string): ProfDef[] => s.trim().split('\n').map(l => { const [id, name, attr, road, base, fx, kit] = l.split('|'); const kv = (t: string) => Object.fromEntries(t.split(' ').filter(Boolean).map(p => { const m = p.match(/^([a-z_0-9]+?)([+-][\d.]+)$/i)!; return [m[1], +m[2]]; })); return { id, name, attr: kv(attr), road, base, fx: kv(fx), kit: kv(kit) }; });
/** fx keys are read by the simulation: wear, fuel, repair, heal, foodyield, forage, craft, parts, hack, morale, turret, wall, power, cook, detect, trade, speed, research, xp, salvage, build */
export const PROFS = P(`mechanic|Mechanic|eng+3 str+1|Vehicle wears 25% slower, roadside repairs go further|Repairs machinery and turrets faster|wear-0.25 repair+0.5 turretfix+0.5|scrap+10 rubber+4 motor+1
doctor|Doctor|med+4 int+1|Treats serious conditions; medicine goes twice as far|Revives and heals defenders overnight|heal+1 medsave+0.5|medicine+4 bandages+4
nurse|Nurse|med+3 lea+1|Daily healing for the whole party; bandages go further|Heals wounded between waves|heal+0.6 stress-0.3|medicine+2 bandages+8
electrician|Electrician|eng+3 int+1|Salvages extra circuits and batteries, charges the car faster|+20% power output, blackouts recover faster|power+0.2 techsalv+0.2|circuit+4 copper+6 battery+1
carpenter|Carpenter|eng+2 str+2|Finds more material when scavenging|Walls and barricades +30% health|wall+0.3 scav+0.15|scrap+8 steel+4
veteran|Veteran|sho+3 str+1|Party takes less hunt damage; ambushes go better|Turrets within reach gain +15% accuracy|turret+0.15 ambush+0.2|ammo_light+30 ammo_heavy+10
hunter|Hunter|sur+3 sho+2|Machines notice you later; better animal hunting and forage|Night scouting reports are more precise|detect-0.2 forage+0.4|ammo_bolt+15 food+15
programmer|Programmer|int+4 eng+1|Can hack locks, kiosks and small drones|Allied machines are 30% stronger|hack+1 ally+0.3|circuit+3 processor+1
farmer|Farmer|sur+3 str+1|Food keeps twice as long; better foraging|Greenhouses yield +40%|spoil-0.5 forage+0.3 farm+0.4|food+40
chef|Chef|sur+1 lea+2|Rations go 20% further and meals raise morale|Kitchen morale doubled|foodsave+0.2 cook+1|food+25
teacher|Teacher|lea+2 int+2|Everyone learns 25% faster|Survivors learn second professions faster|xp+0.25|bandages+2
trucker|Truck driver|sur+1 str+2 agi+1|10% more miles per hour and per gallon|Supply runs return with more|speed+0.1 fuel-0.1 supply+0.25|fuel+5
scientist|Scientist|int+4|Research runs 40% faster; analyzes wrecks|Laboratory output +40%|research+0.4|sensor+2 processor+1
builder|Construction worker|str+3 eng+1|Clears roadblocks in half the time|Builds 25% cheaper|build-0.25 clear+0.5|steel+8 scrap+8
police|Police officer|sho+2 lea+2|Better odds with strangers and raiders|Defenders panic less, better aim|talk+0.2 calm+0.3|ammo_light+24
pizza|Pizza delivery driver|agi+3 per+1|Finds shortcuts: legs are 8% shorter. Knows a guy|Delivers ammo to turrets mid-wave, instantly|short-0.08 speed+0.05 courier+1|food+10 scrip+15
gamer|Unemployed gamer|agi+2 int+1 per+2|+10% critical chance in hunts. Eats chips|Manually controlled turrets deal +25% damage|crit+0.1 manual+0.25|food+8 battery+2`);
export const PROF: Record<string, ProfDef> = Object.fromEntries(PROFS.map(p => [p.id, p]));

export const TRAITS: Dict<{ name: string; d: string; fx: Dict }> = {
  optimist: { name: 'Optimist', d: 'Lifts the group a little every day', fx: { moraleAll: 1.5 } }, grump: { name: 'Grump', d: 'Unhappy, but hard to rattle', fx: { stress: -.35, morale: -1 } }, joker: { name: 'Class clown', d: 'Lowers group stress. Someone will hate it', fx: { stressAll: -1.5 } },
  loner: { name: 'Loner', d: 'Quietly capable, slow to make friends', fx: { rel: -.5, stress: -.2 } }, caretaker: { name: 'Caretaker', d: 'Looks after whoever is worst off', fx: { care: 1 } }, hothead: { name: 'Hothead', d: 'Hits harder, argues more', fx: { dmg: .1, argue: 1 } },
  planner: { name: 'Planner', d: 'Wastes fewer supplies', fx: { save: .06 } }, daredevil: { name: 'Daredevil', d: 'Loves a bad idea; reckless driving relaxes them', fx: { reckless: 1 } }, nervous: { name: 'Nervous', d: 'Spots danger early, sleeps badly', fx: { detect: -.1, fatigue: .15 } },
};
export const STRENGTHS: Dict<{ name: string; attr: AttrId }> = { strong: { name: 'Strong back', attr: 'str' }, quick: { name: 'Quick feet', attr: 'agi' }, clever: { name: 'Clever', attr: 'int' }, sharp: { name: 'Sharp eyes', attr: 'per' }, steady: { name: 'Steady hands', attr: 'sho' }, handy: { name: 'Handy', attr: 'eng' }, kind: { name: 'Good bedside manner', attr: 'med' }, outdoorsy: { name: 'Outdoorsy', attr: 'sur' }, inspiring: { name: 'Inspiring', attr: 'lea' } };
export const WEAKNESSES: Dict<{ name: string; attr: AttrId; d: string }> = { badback: { name: 'Bad back', attr: 'str', d: 'Carries less' }, clumsy: { name: 'Clumsy', attr: 'agi', d: 'Trips on nothing' }, distracted: { name: 'Distracted', attr: 'int', d: 'What were we doing?' }, nearsighted: { name: 'Nearsighted', attr: 'per', d: 'Lost the glasses in Fresno' }, shaky: { name: 'Shaky aim', attr: 'sho', d: 'Too much coffee' }, unhandy: { name: 'All thumbs', attr: 'eng', d: 'Once glued self to a lamp' }, squeamish: { name: 'Squeamish', attr: 'med', d: 'Faints at paper cuts' }, indoorsy: { name: 'Indoorsy', attr: 'sur', d: 'Afraid of moths' }, shy: { name: 'Shy', attr: 'lea', d: 'Whispers warnings' } };
export const LIKES = ['mixtapes', 'crosswords', 'black coffee', 'bad jokes', 'silence', 'sunflower seeds', 'roadside attractions', 'card games', 'star gazing', 'singing along', 'true crime', 'canned peaches', 'football', 'birds (real ones)', 'board games', 'naps'];
export const NAMES = ['Greg', 'Dana', 'Marcus', 'Priya', 'Walt', 'June', 'Hector', 'Lena', 'Otis', 'Carla', 'Ruben', 'Fern', 'Big Mike', 'Yuki', 'Nadia', 'Theo', 'Rosa', 'Earl', 'Imani', 'Doug', 'Sylvia', 'Kwame', 'Bev', 'Tomas', 'Ingrid', 'Ray', 'Mei', 'Stan', 'Lucille', 'Arlo', 'Trish', 'Desmond', 'Pearl', 'Vic', 'Joanie', 'Amir', 'Gloria', 'Wendell', 'Kit', 'Ramona'];
export const ATTRS: { id: AttrId; name: string }[] = [{ id: 'str', name: 'Strength' }, { id: 'agi', name: 'Agility' }, { id: 'int', name: 'Intelligence' }, { id: 'per', name: 'Perception' }, { id: 'sho', name: 'Shooting' }, { id: 'eng', name: 'Engineering' }, { id: 'med', name: 'Medical' }, { id: 'sur', name: 'Survival' }, { id: 'lea', name: 'Leadership' }];
/** Personal starting items. Each survivor brings one. */
export const KITS: Dict<{ name: string; give: Dict }> = { medkit: { name: 'First-aid tin', give: { bandages: 5, medicine: 2 } }, toolbox: { name: "Dad's toolbox", give: { scrap: 10, steel: 5, motor: 1 } }, pantry: { name: 'Pantry box', give: { food: 45 } }, jerrycan: { name: 'Full jerry can', give: { fuel: 7 } }, ammo: { name: 'Ammo tin', give: { ammo_light: 40, ammo_shell: 12 } }, electronics: { name: 'Drawer of old phones', give: { circuit: 6, battery: 2, glass: 4 } }, cash: { name: 'Poker winnings', give: { scrip: 60 } }, cooler: { name: 'Big cooler', give: { water: 40, food: 12 } }, hdmi: { name: 'HDMI cable', give: { copper: 1 } } };
export const CONDITIONS: Dict<{ name: string; d: string; hp: number; cure: 'medicine' | 'bandages' | 'rest'; sev: number }> = {
  dysentery: { name: 'Dysentery', d: 'It is always dysentery', hp: -9, cure: 'medicine', sev: 3 }, infection: { name: 'Infected wound', d: 'Needs medicine soon', hp: -8, cure: 'medicine', sev: 3 }, wound: { name: 'Wounded', d: 'Heals slowly without bandages', hp: -3, cure: 'bandages', sev: 2 }, fracture: { name: 'Broken bone', d: 'Slow, sore, and off duty', hp: -1, cure: 'rest', sev: 2 }, flu: { name: 'Flu', d: 'Spreads in close quarters', hp: -4, cure: 'medicine', sev: 2 }, heatstroke: { name: 'Heatstroke', d: 'Water and shade', hp: -6, cure: 'rest', sev: 2 }, frostbite: { name: 'Frostbite', d: 'Get warm', hp: -5, cure: 'bandages', sev: 2 }, concussion: { name: 'Concussion', d: 'Should not drive', hp: -1, cure: 'rest', sev: 1 }, foodpoison: { name: 'Food poisoning', d: 'The potato salad', hp: -5, cure: 'medicine', sev: 2 }, grief: { name: 'Grieving', d: 'Give it time', hp: 0, cure: 'rest', sev: 1 },
};
const D = (loot: number, machineHp: number, machineDmg: number, machineSense: number, drain: number, wear: number, events: number, salvage: number): DifficultyMods => ({ loot, machineHp, machineDmg, machineSense, drain, wear, events, salvage });
export const DIFFICULTY: Dict<{ name: string; d: string; m: DifficultyMods }> = {
  sunday: { name: 'Sunday Driver', d: 'Generous supplies, drowsy machines. For the scenery.', m: D(1.4, .8, .6, .8, .75, .6, .9, 1.3) }, survivor: { name: 'Survivor', d: 'The intended trip. Some of you will not make it.', m: D(1, 1, 1, 1, 1, 1, 1, 1) }, apocalypse: { name: 'Apocalypse', d: 'Scarce, loud and mean.', m: D(.75, 1.25, 1.35, 1.2, 1.15, 1.3, 1.1, .85) }, nohope: { name: 'No Hope', d: 'Rybot says you can still turn around.', m: D(.55, 1.5, 1.7, 1.4, 1.3, 1.6, 1.25, .7) }, custom: { name: 'Custom', d: 'Set every dial yourself.', m: D(1, 1, 1, 1, 1, 1, 1, 1) },
};
export const WEATHER: Dict<{ name: string; speed: number; vis: number; stress: number }> = { clear: { name: 'Clear', speed: 1, vis: 1, stress: 0 }, cloudy: { name: 'Overcast', speed: 1, vis: .95, stress: 0 }, rain: { name: 'Rain', speed: .88, vis: .75, stress: .4 }, storm: { name: 'Thunderstorm', speed: .7, vis: .55, stress: 1 }, fog: { name: 'Fog', speed: .72, vis: .5, stress: .6 }, heat: { name: 'Heat wave', speed: .95, vis: 1, stress: .5 }, dust: { name: 'Dust storm', speed: .6, vis: .45, stress: 1 }, snow: { name: 'Snow', speed: .65, vis: .65, stress: .8 } };
export const PLACE_TYPES: Dict<{ name: string; loot: Dict; danger: number; pop: number; rolls: number }> = {
  city: { name: 'City', loot: { food: 8, water: 8, medicine: 1.2, scrap: 8, circuit: 2, plastic: 4, glass: 4, copper: 3, ammo_light: 8, scrip: 10, sensor: 1, processor: .4, cells: 1 }, danger: 3, pop: .3, rolls: 7 }, town: { name: 'Town', loot: { food: 10, water: 9, bandages: 2, scrap: 6, steel: 2, ammo_light: 8, ammo_shell: 4, scrip: 8, battery: .8 }, danger: 1.6, pop: .5, rolls: 5 }, gas: { name: 'Gas station', loot: { fuel: 4.5, food: 5, water: 6, rubber: 3, battery: 1 }, danger: 1.2, pop: .2, rolls: 4 }, rest: { name: 'Rest stop', loot: { water: 10, food: 4, plastic: 3, scrip: 3 }, danger: .8, pop: .3, rolls: 3 }, grocery: { name: 'Grocery store', loot: { food: 26, water: 16, plastic: 3, medicine: .5 }, danger: 1.5, pop: .1, rolls: 5 },
  military: { name: 'Military base', loot: { ammo_heavy: 12, ammo_light: 20, steel: 6, titanium: .8, medicine: 1.5, optic: 1, cells: 3, sensor: 1 }, danger: 4, pop: .1, rolls: 6 }, hospital: { name: 'Hospital', loot: { medicine: 5, bandages: 8, water: 5, circuit: 1, glass: 3 }, danger: 2.6, pop: .2, rolls: 5 }, farm: { name: 'Farm', loot: { food: 22, dirty_water: 14, fuel: 2.5, steel: 3, motor: .8, hydraulic: .5 }, danger: 1.5, pop: .4, rolls: 5 }, industrial: { name: 'Industrial park', loot: { scrap: 14, steel: 8, copper: 5, motor: 2, hydraulic: 1.2, servo: 1, aluminum: 4 }, danger: 2.6, pop: .1, rolls: 6 }, mall: { name: 'Shopping mall', loot: { food: 8, plastic: 8, battery: 2.5, circuit: 3, glass: 5, scrip: 20, optic: .4 }, danger: 2.6, pop: .2, rolls: 6 },
  junkyard: { name: 'Junkyard', loot: { scrap: 18, steel: 6, rubber: 5, motor: 2, aluminum: 5, battery: 1.5, fuel: 1.5 }, danger: 1.8, pop: .3, rolls: 6 }, lab: { name: 'Research laboratory', loot: { processor: 1.5, sensor: 2, circuit: 4, optic: 1.2, cells: 5, power_core: .35, rare_component: .15 }, danger: 3.6, pop: .05, rolls: 6 }, park: { name: 'National park', loot: { food: 8, water: 16, dirty_water: 10 }, danger: 1.4, pop: .2, rolls: 3 }, factory: { name: 'Machine factory', loot: { servo: 3, motor: 3, circuit: 4, processor: 1.2, titanium: 1.4, power_core: .5, steel: 8, rare_component: .2, cells: 4 }, danger: 5, pop: 0, rolls: 7 }, settlement: { name: 'Survivor settlement', loot: { food: 4, water: 5, scrip: 3 }, danger: .4, pop: 1, rolls: 2 }, bunker: { name: 'Underground bunker', loot: { food: 18, water: 14, medicine: 3, ammo_heavy: 10, cells: 4, battery: 2, circuit: 2 }, danger: 2, pop: .4, rolls: 6 }, suburb: { name: 'Abandoned suburb', loot: { food: 9, water: 8, battery: 1.5, plastic: 4, scrap: 5, circuit: 1.5, bandages: 1.5, scrip: 6 }, danger: 2, pop: .2, rolls: 5 }, home: { name: "Rybot's place", loot: {}, danger: 0, pop: 1, rolls: 0 }, roadside: { name: 'Roadside', loot: { scrap: 4, rubber: 1.5, food: 2, fuel: .6 }, danger: 1.2, pop: 0, rolls: 2 },
};
export const HAZARDS = ['none', 'none', 'none', 'chemical spill', 'collapsed overpass', 'wildfire smoke', 'flooded streets', 'minefield', 'radiation signs', 'feral vending machines'];
export const FACTIONS: Dict<{ name: string; d: string }> = { none: { name: 'Unclaimed', d: 'Nobody holds this place' }, hoa: { name: 'H.O.A.', d: 'Homeostatic Oversight Authority. The machine intelligence itself' }, unplugged: { name: 'The Unplugged', d: 'Friendly survivors who gave up electricity' }, truckers: { name: 'Free Haulers', d: 'Truckers. Fair traders with a radio net' }, rustkings: { name: 'Rust Kings', d: 'Scavenger gang. Deals, sometimes' } };
