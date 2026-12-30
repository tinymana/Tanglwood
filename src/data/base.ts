import type { Dict } from '../core/types'; import { kv } from './weapons';
export interface StructDef { id: string; name: string; n: number; hp: number; cost: Dict; power: number; cat: 'wall' | 'defense' | 'power' | 'production'; mount?: 'any' | 'sniper' | 'energy' | 'porch'; range?: number; dmg?: number; crew?: string; d: string; fx: Dict; block: boolean; req?: number; max?: number }
const S = (s: string): StructDef[] => s.trim().split('\n').map(l => { const p = l.split('|'); return { id: p[0], name: p[1], n: +p[2], hp: +p[3], cost: kv(p[4].replace(/=/g, '')), power: +p[5], cat: p[6] as StructDef['cat'], mount: (p[7] || undefined) as any, range: +p[8] || undefined, dmg: +p[9] || undefined, crew: p[10] || undefined, fx: kv(p[11].replace(/=/g, '')), block: p[12] === '1', req: +p[13] || 0, d: p[14], max: +p[15] || undefined }; });
//id|name|tiles|hp|cost|power(+makes/-uses)|cat|mount|range|dmg|crew|fx|block|night req|desc|max
export const STRUCTS = S(`barricade|Barricade|1|160|scrap=8|0|wall||||||1|0|Sandbags, planks, stubbornness
wall|Reinforced wall|1|480|scrap=8 steel=6|0|wall||||||1|2|Concrete and rebar. Slows down even the polite ones
gate|Gate|1|360|steel=8 motor=1|0|wall|||||gate1|0|2|Your people walk through. Machines do not
turret_mount|Turret mount|1|220|scrap=12 steel=5 servo=1|-1|defense|any|||||1|0|Bolt any gun you built onto it. It keeps its name
porch_mount|Porch mount|1|200|scrap=10 steel=3|0|defense|porch||||rate10|1|0|No power needed. Shotguns and launchers love it
sniper_nest|Sniper nest|1|190|scrap=16 steel=6 servo=1|-1|defense|sniper||||range40|1|1|Tall. Rifles and bows see 40% further from it
energy_mount|Energy platform|1|240|steel=8 circuit=5 copper=6 servo=1|-3|defense|energy||||rate20|1|2|Feeds machine-tech weapons. 20% faster fire
watchtower|Watchtower|1|230|scrap=18 steel=4|0|defense||8||guard|vision5|1|0|Post a survivor here: longer range, better aim
electric_fence|Electric fence|1|140|copper=5 battery=1 steel=2|-2|defense||1.4|26|||1|2|Zaps whatever leans on it
emp_tower|EMP tower|1|230|copper=12 circuit=6 sensor=2 battery=2|-5|defense||5.5|34|||1|4|Pulses. Machines nap
shield_gen|Energy shield|1|260|power_core=1 circuit=8 titanium=2|-8|defense||4.5|||absorb60|1|6|Soaks incoming fire for everything nearby
drone_hangar|Drone hangar|2|300|motor=5 sensor=4 circuit=8 aluminum=10|-4|defense||12|16|||1|5|Two friendly drones circle the property
searchlight|Searchlight|1|110|battery=1 glass=3 steel=2|-1|defense||7|||light1|1|0|Turrets nearby hit 20% more at night
repair_station|Repair station|1|210|steel=6 servo=3 motor=2|-3|defense||5||mechanic|repair6|1|3|Arms that fix nearby structures mid-fight
decoy|Decoy emitter|1|130|plastic=6 battery=1 circuit=2|-1|defense||6|||lure1|1|1|Dressed like Rybot. Machines hate it personally
machine_trap|Machine trap|1|90|steel=6 scrap=4|0|defense||.8|140|||0|0|Snaps once a night. Resets at dawn
generator|Generator|1|240|steel=10 motor=3 copper=4|8|power|||||fuelday2|1|0|Eight units. Burns 2 gallons a night. Loud and loved
solar|Solar panel|1|110|glass=6 copper=4 circuit=2|3|power||||||1|0|Three units, no fuel. Charges the batteries by day
battery|Battery bank|1|170|battery=4 copper=5|0|power|||||store30|1|1|Stores 30 units for when it all goes dark
water_collector|Water collector|1|130|plastic=6 aluminum=3|0|production|||||water14|1|0|14 quarts a day, more when it rains
greenhouse|Greenhouse|2|180|glass=10 plastic=8 scrap=8|-1|production||||farmer|food13|1|0|13 lb of food a day. Tomatoes, mostly
kitchen|Kitchen|2|260|scrap=14 steel=4 copper=2|-1|production||||chef|morale3|1|1|Hot meals: +morale, 15% less food eaten|1
medical|Medical station|2|250|scrap=10 plastic=8 glass=3 bandages=4|-2|production||||doctor|heal8|1|1|Everyone heals between nights. Saves the downed
ammo_shop|Ammunition workshop|2|280|steel=10 scrap=14 motor=1|-2|production||||mechanic|ammo1|1|1|Makes whatever ammo you are shortest on, daily
research_lab|Research laboratory|2|250|circuit=8 glass=6 sensor=2 processor=1|-4|production||||scientist|rp16|1|2|+16 research a day|2
fabricator|Machine fabricator|2|320|steel=14 servo=5 motor=4 processor=2|-6|production||||programmer|parts1|1|4|Turns scrap into circuits, servos and motors|2
storage|Storage building|2|300|scrap=16 steel=6|0|production|||||store2|1|1|Protects a quarter of your supplies if the house is breached
housing|Survivor housing|2|280|scrap=20 steel=4 plastic=6|-1|production|||||beds4|1|1|Four more beds. Fewer arguments
robot_bay|Robot bay|2|340|steel=16 servo=6 processor=2 power_core=1|-5|production||||programmer|ally1|1|5|Builds and mends allied machines|2`);
export const STRUCT: Record<string, StructDef> = Object.fromEntries(STRUCTS.map(s => [s.id, s]));
export const LEVELMUL = [1, 1, 1.45, 2];
export const RYLV: { lv: number; name: string; cost: Dict; d: string }[] = [
  { lv: 1, name: 'Beverage dispenser', cost: {}, d: 'Everyone near him recovers stress. He is doing his best' }, { lv: 2, name: 'Repair arm', cost: { servo: 3, motor: 2, steel: 6 }, d: 'Fixes damaged structures during the night' }, { lv: 3, name: 'Threat radar', cost: { sensor: 4, circuit: 5 }, d: 'Night reports show where they will come from' }, { lv: 4, name: 'Defensive weapon module', cost: { steel: 14, servo: 4, ammo_heavy: 20 }, d: 'He gets a gun. He is careful with it' }, { lv: 5, name: 'EMP generator', cost: { copper: 16, battery: 4, circuit: 8 }, d: 'Ability: shut down everything around him' }, { lv: 6, name: 'Dual weapon mounts', cost: { titanium: 5, servo: 6, motor: 4 }, d: 'Twice the gun, same jersey' }, { lv: 7, name: 'Rocket propulsion', cost: { titanium: 6, fuel: 12, processor: 2 }, d: 'Moves four times faster. Lands on things' }, { lv: 8, name: 'Satellite communication', cost: { sensor: 6, processor: 4, optic: 4 }, d: 'Ability: call down a strike anywhere' }, { lv: 9, name: 'Heavy combat chassis', cost: { titanium: 16, steel: 40, power_core: 2 }, d: 'Three times the health, half the damage taken' }, { lv: 10, name: 'RYBOT 3000', cost: { rare_component: 3, power_core: 3, processor: 6, titanium: 12 }, d: 'Everything, all the time. The jersey still fits' },
];
export interface Zone { id: string; name: string; x: number; y: number; kind: 'homes' | 'community' | 'utility' | 'factory' | 'route' | 'clubhouse'; tier: number; adj: string[]; mission: { species?: string; n?: number; boss?: string }; give: Dict; bonus: string; d: string }
const Z = (s: string): Zone[] => s.trim().split('\n').map(l => { const p = l.split('|'); const [a, n] = p[7].split('*'); return { id: p[0], name: p[1], x: +p[2], y: +p[3], kind: p[4] as Zone['kind'], tier: +p[5], adj: p[6].split(','), mission: a.startsWith('boss') ? { boss: a } : { species: a, n: +n }, give: kv(p[8].replace(/=/g, '')), bonus: p[9], d: p[10] }; });
export const ZONES = Z(`home|Rybot's place|50|60|homes|0|deb,cul,creek|x*0|scrip=0||Shoes off
deb|Deb's house|33|66|homes|1|home,school,market|patrol_hound*4|food=30 ammo_shell=20|food4|The casserole situation can finally be resolved
cul|Hickory Court|63|47|homes|1|home,substation,golf|lawn_flamingo*5|plastic=14 battery=3|beds2|Eleven houses. One is entirely flamingos
creek|Creek Trail|62|76|route|1|home,camp,rail|recon_hound*3|dirty_water=30 fuel=8|water8|The kids used to build dams here
school|Tanglwood Elementary|18|55|community|2|deb,church|shield_unit*2|medicine=5 bandages=10|people|Thirty people behind a door made of desks
market|Shop & Save|24|82|homes|2|deb,rail|cart_ox*4|food=90 water=60|food8|The carts have gone feral
substation|Substation 7|78|38|utility|2|cul,mill,dam|cable_eel*4|copper=24 battery=6|power6|Turn it on and see who cheers
golf|Municipal Golf Course|50|28|route|2|cul,clubhouse,church|mower_tortoise*6|scrip=120 fuel=14|scout|Still immaculate. Still playing through
church|St. Barbara's|24|34|community|3|school,golf|heavy_gunner*2|food=40 scrip=60|people|They ring the bell so the machines go there
camp|Camp Wapasha|80|74|community|3|creek,dam|stalker*3|food=30 ammo_bolt=30|people|Forty scouts, zero supervision, excellent knots
rail|Rail yard|44|90|route|3|creek,market,mill|highway_boar*3|steel=60 fuel=30|trade|A line to Scranton, if somebody clears it
dam|Lake dam|90|55|utility|3|substation,camp,mill|siege_walker*1|motor=8 hydraulic=6|power10|Enough power for a town. That is the idea
mill|Assembly Plant 4|88|24|factory|4|substation,dam,rail,clubhouse|scrap_compactor*2|servo=12 processor=6 titanium=10|allies|It makes the wolves. It could make something else
clubhouse|The Clubhouse|66|10|clubhouse|6|golf,mill|boss_strider*1|rare_component=4 power_core=4|final|Pool access`);
export const ZONE: Record<string, Zone> = Object.fromEntries(ZONES.map(z => [z.id, z]));
