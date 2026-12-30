/** The road network: authored cities and highways, plus seeded roadside stops and shortcuts. Rebuilt from the seed, never saved. */
import map from '../data/map.json'; import type { Biome, MapEdge, MapNode, NodeState } from './types'; import { Rng, hash } from './rng'; import { HAZARDS, PLACE_TYPES } from '../data/basics';
export const MAP = map as unknown as { w: number; h: number; states: { n: string; d: string }[]; borders: string; coast: string; places: (MapNode & { lat: number; lon: number })[]; roads: { a: string; b: string; road: string; miles: number }[] };
export interface World { nodes: Record<string, MapNode>; edges: Record<string, MapEdge>; adj: Record<string, string[]>; dist: Record<string, number>; list: MapNode[] }
const A = ['Dinkle', 'Lost Mule', 'Red Rooster', 'Big Lou', 'Two Moons', 'Sagebrush', 'Pickett', 'Halfway', 'Buckeye', 'Starlite', 'Copper', 'Willow', 'Old Mill', 'Silver', 'Hickory', 'Dusty', 'Maple', 'Thunder', 'Blue Heron', 'Pumpkin', 'Whistler', 'Granny', 'Cedar', 'Lonesome', 'Triple Six', 'Paradise', 'Kettle', 'Rattler', 'Harmony', 'Boone', 'Clover', 'Mud Lick', 'Crooked', 'Tumble', 'Moonpie', 'Cactus Jack', 'Junebug', 'Possum', 'Santa Fe', 'Prairie'];
const NM: Record<string, string[]> = { gas: ['Gas & Go', 'Fuel Stop', 'Truck Stop', 'Filling Station'], rest: ['Rest Area', 'Scenic Overlook', 'Picnic Area'], town: ['Junction', 'Corners', 'Springs', 'Falls', 'Flats'], farm: ['Farm', 'Orchard', 'Ranch', 'Dairy'], grocery: ['Food Barn', 'Market', 'Super Saver'], junkyard: ['Auto Salvage', 'Pick-n-Pull', 'Scrapyard'], industrial: ['Industrial Park', 'Quarry', 'Rail Yard'], hospital: ['County Clinic', 'Urgent Care'], suburb: ['Estates', 'Meadows', 'Commons'], settlement: ['Camp', 'Holdout', 'Commune'], bunker: ['Shelter', 'Silo 9', 'Vault-O-Rama'], military: ['Armory', 'Checkpoint'], mall: ['Outlets', 'Galleria'], park: ['State Park', 'Campground', 'Cave Tours'], factory: ['Assembly Plant', 'Machine Works'], lab: ['Field Station'] };
const MIX: [string, number][] = [['gas', 24], ['rest', 13], ['town', 14], ['farm', 11], ['grocery', 7], ['junkyard', 8], ['industrial', 5], ['hospital', 3], ['suburb', 5], ['settlement', 5], ['bunker', 2], ['military', 3], ['mall', 2], ['park', 5], ['factory', 2], ['lab', 1]];
let cache: { seed: number; w: World } | null = null;
export function world(seed: number): World {
  if (cache?.seed === seed) return cache.w;
  const g = new Rng(seed ^ 0x51f15e); const nodes: World['nodes'] = {}, edges: World['edges'] = {}, adj: World['adj'] = {};
  const add = (n: MapNode) => { nodes[n.id] = n; adj[n.id] = []; };
  const link = (a: string, b: string, road: string, miles: number, danger: number, quality: number) => { const id = a + '~' + b; edges[id] = { id, a, b, road, miles: Math.round(miles), danger, quality }; adj[a].push(id); adj[b].push(id); };
  for (const p of MAP.places) add({ id: p.id, name: p.name, st: p.st, x: p.x, y: p.y, type: p.type, biome: p.biome });
  const used = new Set<string>(); const mids: string[] = []; let k = 0;
  for (const r of MAP.roads) {
    const a = nodes[r.a], b = nodes[r.b]; const n = Math.max(0, Math.round(r.miles / 105) - 1) + (r.miles > 70 && r.miles < 150 && g.chance(.3) ? 1 : 0);
    const q = r.road.startsWith('I-') ? .86 : r.road.startsWith('US') ? .74 : .62; let prev = a.id; const nx = -(b.y - a.y), ny = b.x - a.x, L = Math.hypot(nx, ny) || 1;
    for (let i = 1; i <= n; i++) {
      const t = i / (n + 1) + g.r(-.05, .05); const off = g.r(-7, 7); const type = g.weighted(MIX, m => m[1])[0]; let name = '';
      do { name = `${g.pick(A)} ${g.pick(NM[type])}`; } while (used.has(name)); used.add(name);
      const near = t < .5 ? a : b; const id = 'w' + (k++); add({ id, name, st: near.st, x: a.x + (b.x - a.x) * t + nx / L * off, y: a.y + (b.y - a.y) * t + ny / L * off, type, biome: near.biome === 'suburb' ? 'appalachia' : near.biome });
      link(prev, id, r.road, r.miles / (n + 1) * g.r(.93, 1.07), 1 + g.f() * .8, q + g.r(-.08, .06)); prev = id; mids.push(id);
    }
    link(prev, b.id, r.road, r.miles / (n + 1), 1 + g.f() * .8, q + g.r(-.08, .06));
  }
  let sc = 0; // dirt-road shortcuts between nearby stops on different highways
  for (const id of g.shuffle([...mids])) { if (sc >= 16) break; const m = nodes[id]; const c = mids.map(o => nodes[o]).filter(o => o.id !== id && o.x > m.x + 25 && Math.hypot(o.x - m.x, o.y - m.y) < 78 && !adj[id].some(e => edges[e].a === o.id || edges[e].b === o.id)); if (!c.length) continue; const o = g.pick(c); link(id, o.id, g.pick(['Coyote Cutoff', 'Old Logging Rd', 'Dry Creek Rd', 'Farm Rd 9', 'Service Tunnel', 'Shortcut (says Greg)']), Math.hypot(o.x - m.x, o.y - m.y) * 2.35, 2.6, .45); sc++; }
  const dist: World['dist'] = {}; const Q = [['tanglwood', 0] as [string, number]];
  while (Q.length) { Q.sort((x, y) => x[1] - y[1]); const [u, d] = Q.shift()!; if (dist[u] !== undefined) continue; dist[u] = d; for (const e of adj[u]) { const E = edges[e]; const v = E.a === u ? E.b : E.a; if (dist[v] === undefined) Q.push([v, d + E.miles]); } }
  const w = { nodes, edges, adj, dist, list: Object.values(nodes) }; cache = { seed, w }; return w;
}
export const other = (e: MapEdge, n: string) => e.a === n ? e.b : e.a;
export function freshNode(seed: number, n: MapNode): NodeState {
  const g = new Rng(seed ^ hash(n.id)); const T = PLACE_TYPES[n.type]; const fac = n.type === 'settlement' ? g.pick(['unplugged', 'truckers', 'unplugged']) : n.type === 'factory' || n.type === 'lab' ? 'hoa' : g.chance(.16) ? 'hoa' : g.chance(.12) ? 'rustkings' : g.chance(.1) ? 'truckers' : 'none';
  return { visits: 0, depletion: 0, activity: Math.round(T.danger * 14 + g.r(-8, 14) + (fac === 'hoa' ? 14 : 0)), faction: fac, pop: Math.round(T.pop * g.r(8, 60)), hazard: g.pick(HAZARDS), recruit: (n.type === 'settlement' && g.chance(.55)) || g.chance(.05) };
}
export const STATE_NAMES: Record<string, string> = { CA: 'California', NV: 'Nevada', AZ: 'Arizona', UT: 'Utah', NM: 'New Mexico', CO: 'Colorado', WY: 'Wyoming', SD: 'South Dakota', NE: 'Nebraska', KS: 'Kansas', TX: 'Texas', OK: 'Oklahoma', MO: 'Missouri', IA: 'Iowa', MN: 'Minnesota', WI: 'Wisconsin', IL: 'Illinois', AR: 'Arkansas', TN: 'Tennessee', LA: 'Louisiana', MS: 'Mississippi', AL: 'Alabama', GA: 'Georgia', KY: 'Kentucky', IN: 'Indiana', OH: 'Ohio', MI: 'Michigan', WV: 'West Virginia', VA: 'Virginia', NC: 'North Carolina', DC: 'Washington, DC', NY: 'New York', PA: 'Pennsylvania' };
export type { Biome };
