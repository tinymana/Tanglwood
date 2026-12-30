import type { Dict } from '../core/types';
export interface VehDef { id: string; name: string; mpg: number; tank: number; speed: number; cargo: number; seats: number; dur: number; armor: number; noise: number; rel: number; off: number; slots: number; d: string; electric?: boolean }
const V = (s: string): VehDef[] => s.trim().split('\n').map(l => { const p = l.split('|'); const n = p.slice(2, 13).map(Number); return { id: p[0], name: p[1], mpg: n[0], tank: n[1], speed: n[2], cargo: n[3], seats: n[4], dur: n[5], armor: n[6], noise: n[7], rel: n[8], off: n[9], slots: n[10], d: p[13], electric: p[0] === 'electric_truck' }; });
//        id|name|mpg|tank|speed|cargo|seats|dur|armor|noise|rel|off|slots
export const VEHICLES = V(`sedan|Old Compact Sedan|34|11|62|420|5|70|0|2|.8|.2|3|Sips fuel, slips past machines, holds almost nothing.
wagon|Wood-Paneled Wagon|22|18|60|720|6|85|2|3|.8|.35|5|The one from the poster. Good at everything, great at vibes.
minivan|Minivan|24|18|58|780|7|75|1|2|.85|.2|5|Cup holders for the whole apocalypse.
pickup|Pickup Truck|18|24|60|1050|5|105|3|4|.85|.7|5|Hauls salvage like it was born to.
suv|SUV|17|24|60|850|7|105|4|4|.75|.75|6|Tough, thirsty and finally off the pavement.
camper_van|Camper Van|19|20|54|880|5|80|1|3|.7|.3|6|Sleep in the back, regret nothing.
rv|Recreational Vehicle|10|48|48|1700|8|100|2|6|.65|.1|9|A house that is late for everything.
school_bus|School Bus|9|58|48|2100|12|140|4|7|.7|.2|10|Room for everyone. Machines can hear it from Ohio.
electric_truck|Electric Truck|46|13|66|820|5|95|4|1|.75|.6|5|Silent and quick. Runs on charge: solar, batteries, or luck.`);
export const VEH: Record<string, VehDef> = Object.fromEntries(VEHICLES.map(v => [v.id, v]));
export const COMPS: Dict<{ name: string; cost: Dict; wear: number }> = { engine: { name: 'Engine', cost: { steel: 4, motor: 1 }, wear: 1 }, transmission: { name: 'Transmission', cost: { steel: 4, scrap: 4 }, wear: .7 }, tires: { name: 'Tires', cost: { rubber: 5 }, wear: 1.5 }, suspension: { name: 'Suspension', cost: { steel: 4, rubber: 1 }, wear: 1 }, battery: { name: 'Battery', cost: { battery: 1 }, wear: .6 }, radiator: { name: 'Radiator', cost: { copper: 2, aluminum: 2 }, wear: .9 }, fuel: { name: 'Fuel system', cost: { rubber: 2, copper: 1 }, wear: .6 }, windows: { name: 'Windows', cost: { glass: 4 }, wear: .4 }, body: { name: 'Body panels', cost: { scrap: 8 }, wear: .5 }, electrical: { name: 'Electrical', cost: { copper: 2, circuit: 1 }, wear: .6 } };
export interface VehUp { id: string; name: string; art?: string; cost: Dict; hours: number; ws: number; d: string; fx: Dict; blueprint?: boolean }
export const VEH_UPS: VehUp[] = [
  { id: 'armor', name: 'Reinforced armor', art: 'armor', cost: { steel: 16, scrap: 20 }, hours: 8, ws: 2, d: '-35% damage to vehicle and party on the road. Heavier.', fx: { armor: 5, mpg: -.08 } },
  { id: 'roof_storage', name: 'Roof storage', art: 'roof_storage', cost: { scrap: 14, steel: 4, rubber: 2 }, hours: 4, ws: 1, d: '+220 lb of cargo under a tarp.', fx: { cargo: 220 } },
  { id: 'aux_tank', name: 'Auxiliary fuel tanks', art: 'aux_tank', cost: { steel: 8, rubber: 3, copper: 2 }, hours: 5, ws: 1, d: '+60% fuel (or battery) capacity.', fx: { tank: .6 } },
  { id: 'solar', name: 'Solar panels', art: 'solar', cost: { glass: 10, circuit: 5, copper: 5, aluminum: 4 }, hours: 8, ws: 3, d: 'Charges the car and makes energy cells in daylight.', fx: { solar: 1 } },
  { id: 'offroad', name: 'Off-road tires', art: 'wheel', cost: { rubber: 14, steel: 5 }, hours: 5, ws: 1, d: 'Shortcuts and bad weather stop hurting. -40% tire wear.', fx: { off: .4, tire: -.4 } },
  { id: 'bumper', name: 'Reinforced bumper', art: 'bumper', cost: { steel: 14 }, hours: 4, ws: 1, d: 'Ram roadblocks and small machines. Very satisfying.', fx: { ram: 1, armor: 1 } },
  { id: 'workshop', name: 'Mobile workshop', art: 'workshop', cost: { steel: 10, scrap: 14, motor: 2 }, hours: 8, ws: 2, d: 'Craft while driving, 25% faster.', fx: { workshop: 1, craft: .25 } },
  { id: 'lab', name: 'Electronics laboratory', art: 'lab', cost: { circuit: 8, sensor: 3, processor: 1, glass: 4 }, hours: 10, ws: 3, d: '+50% research; radio reaches further.', fx: { research: .5 } },
  { id: 'medbay', name: 'Medical station', cost: { medicine: 3, bandages: 6, plastic: 8, aluminum: 4 }, hours: 6, ws: 2, d: 'Conditions stop getting worse on the road.', fx: { med: 1 } },
  { id: 'bunks', name: 'Sleeping quarters', cost: { scrap: 12, plastic: 8, rubber: 3 }, hours: 6, ws: 1, d: 'Rest while moving. Fatigue builds 45% slower.', fx: { rest: .45 } },
  { id: 'purifier', name: 'Water purifier', art: 'purifier', cost: { plastic: 8, copper: 4, glass: 3, motor: 1 }, hours: 6, ws: 2, d: 'Turns dirty water clean as you drive.', fx: { purify: 1 } },
  { id: 'drone_pad', name: 'Drone deployment pad', art: 'drone_pad', cost: { sensor: 4, circuit: 5, motor: 3, aluminum: 6 }, hours: 10, ws: 4, d: 'Scouts the road ahead and marks machines in hunts.', fx: { drone: 1 } },
  { id: 'gun_mount', name: 'Roof gun mount', art: 'gun_mount', cost: { steel: 14, servo: 3, motor: 2, circuit: 2 }, hours: 10, ws: 3, d: 'Covers your extraction point and wins road ambushes.', fx: { gun: 1 } },
];
export const VUP: Record<string, VehUp> = Object.fromEntries(VEH_UPS.map(u => [u.id, u]));
export const PACES: Dict<{ name: string; hours: number; speed: number; wear: number; fuel: number; stress: number; noise: number; danger: number; d: string }> = {
  cautious: { name: 'Cautious', hours: 7, speed: .75, wear: .6, fuel: .9, stress: -.3, noise: .6, danger: .7, d: 'Slow, quiet, kind to the car' }, normal: { name: 'Normal', hours: 9, speed: 1, wear: 1, fuel: 1, stress: 0, noise: 1, danger: 1, d: 'Speed limit plus five' },
  fast: { name: 'Fast', hours: 11, speed: 1.22, wear: 1.6, fuel: 1.2, stress: .5, noise: 1.4, danger: 1.2, d: 'Making good time' }, reckless: { name: 'Reckless', hours: 14, speed: 1.45, wear: 2.6, fuel: 1.45, stress: 1.1, noise: 2, danger: 1.5, d: 'Something will fall off' },
};
export const RATIONS: Dict<{ name: string; food: number; morale: number; d: string }> = { generous: { name: 'Generous', food: 1.4, morale: 1.6, d: 'Seconds for everybody' }, normal: { name: 'Normal', food: 1, morale: 0, d: 'Three squares, one of them beans' }, restricted: { name: 'Restricted', food: .6, morale: -1.5, d: 'Half a can each' }, emergency: { name: 'Emergency', food: .3, morale: -4, d: 'Ketchup packets' } };
