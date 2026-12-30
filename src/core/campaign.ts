/** Campaign creation and the small helpers every system leans on. */
import type { AttrId, Campaign, Dict, DifficultyMods, Mode, Part, Survivor, Weapon } from './types'; import { SAVE_VERSION } from './types'; import { Rng, clamp, crng, hash, uid } from './rng';
import { ATTRS, CONDITIONS, DIFFICULTY, KITS, LIKES, NAMES, PROF, PROFS, RES, STRENGTHS, TRAITS, WEAKNESSES } from '../data/basics'; import { COMPS, VEH, VEHICLES, VUP } from '../data/vehicles'; import { FRAME, PARTDEF } from '../data/weapons'; import { freshNode, world } from './world';
export const START_HOUR = 8; const EPOCH = Date.UTC(2047, 7, 26);
export const day = (c: Campaign) => Math.floor((c.hour + START_HOUR) / 24) + 1;
export const tod = (c: Campaign) => (c.hour + START_HOUR) % 24;
export const dateStr = (c: Campaign) => new Date(EPOCH + (c.hour + START_HOUR) * 36e5).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric', timeZone: 'UTC' });
export const month = (c: Campaign) => new Date(EPOCH + (c.hour + START_HOUR) * 36e5).getUTCMonth();
export const clock = (c: Campaign) => { const D = c.defense; const t = D && c.act > 1 && D.phase !== 'night' ? 21 - D.dayHours : tod(c), h = Math.floor(t), m = Math.floor((t - h) * 60); return `${h % 12 || 12}:${String(m).padStart(2, '0')} ${h < 12 ? 'AM' : 'PM'}`; };
export const isNight = (c: Campaign) => { const t = tod(c); return t < 6 || t >= 20; };
export const mods = (c: Campaign): DifficultyMods => c.custom || DIFFICULTY[c.difficulty].m;
export const alive = (c: Campaign) => c.party.filter(s => s.alive);
export const able = (c: Campaign) => c.party.filter(s => s.alive && !s.downed && s.hp > 15);
/** Sum of a profession/trait effect across the living party. Second professions count half. */
export function fx(c: Campaign, k: string, best = false): number { let t = 0; for (const s of c.party) { if (!s.alive) continue; const v = (PROF[s.prof]?.fx[k] || 0) + (s.prof2 ? (PROF[s.prof2]?.fx[k] || 0) * .5 : 0) + (TRAITS[s.trait]?.fx[k] || 0); t = best ? (Math.abs(v) > Math.abs(t) ? v : t) : t + v; } return t; }
export const sfx = (s: Survivor, k: string) => (PROF[s.prof]?.fx[k] || 0) + (s.prof2 ? (PROF[s.prof2]?.fx[k] || 0) * .5 : 0) + (TRAITS[s.trait]?.fx[k] || 0);
export const best = (c: Campaign, a: AttrId) => able(c).reduce((m, s) => Math.max(m, s.attr[a]), 0);
export const bestS = (c: Campaign, a: AttrId) => able(c).sort((x, y) => y.attr[a] - x.attr[a])[0] || alive(c)[0];
export const has = (c: Campaign, cost: Dict) => Object.entries(cost).every(([k, v]) => (k.startsWith('i_') ? c.items[k] || 0 : c.res[k] || 0) >= v - 1e-6);
export const pay = (c: Campaign, cost: Dict) => { for (const [k, v] of Object.entries(cost)) give(c, k, -v); };
export function give(c: Campaign, k: string, n: number) { if (k.startsWith('i_')) { c.items[k] = Math.max(0, (c.items[k] || 0) + n); return; } if (!RES[k]) return; if (k === 'food' && n > 0) c.freshness = (c.freshness * (c.res.food || 0) + 100 * n) / ((c.res.food || 0) + n || 1); c.res[k] = Math.max(0, +((c.res[k] || 0) + n).toFixed(2)); }
export const vdef = (c: Campaign) => VEH[c.vehicle.type]; export const hasUp = (c: Campaign, u: string) => c.vehicle.ups.includes(u);
export const upFx = (c: Campaign, k: string) => c.vehicle.ups.reduce((t, u) => t + (VUP[u]?.fx[k] || 0), 0);
export const capacity = (c: Campaign) => c.act > 1 ? 99999 : Math.round(vdef(c).cargo + upFx(c, 'cargo') + alive(c).reduce((t, s) => t + s.attr.str * 4, 0));
export const tank = (c: Campaign) => vdef(c).tank * (1 + upFx(c, 'tank'));
export const weaponWeight = (w: Weapon) => { let x = FRAME[w.frame].weight, m = 1; for (const p of Object.values(w.parts)) if (p) m += (PARTDEF[p.def].mods.weight || 0) / 100; return x * Math.max(.4, m); };
export const cargo = (c: Campaign) => { let t = 0; for (const [k, v] of Object.entries(c.res)) t += v * (RES[k]?.w || 0); for (const w of c.weapons) t += weaponWeight(w); t += c.parts.length * 2; for (const v of Object.values(c.items)) t += v; return Math.round(t); };
export const vhp = (c: Campaign) => { const v = Object.values(c.vehicle.comp); return v.reduce((a, b) => a + b, 0) / v.length; };
export const nodeOf = (c: Campaign, id = c.pos.node) => world(c.seed).nodes[id];
export function nstate(c: Campaign, id = c.pos.node) { return c.nodes[id] ||= freshNode(c.seed, nodeOf(c, id)); }
export const milesLeft = (c: Campaign) => { const w = world(c.seed); if (c.pos.edge) { const e = w.edges[c.pos.edge]; return Math.round(Math.min(w.dist[c.pos.to!] + e.miles - c.pos.mile, w.dist[c.pos.node] + c.pos.mile)); } return Math.round(w.dist[c.pos.node]); };
export function say(c: Campaign, t: string, k?: 'bad' | 'good' | 'radio' | 'info') { c.log.push({ h: c.hour, t, k }); if (c.log.length > 160) c.log.splice(0, 40); }
export const curBiome = (c: Campaign) => { if (c.act > 1) return 'suburb' as const; const n = nodeOf(c); if (!c.pos.edge) return n.biome; const e = world(c.seed).edges[c.pos.edge]; return c.pos.mile / e.miles > .5 ? nodeOf(c, c.pos.to!).biome : n.biome; };
export const curState = (c: Campaign) => c.act > 1 ? 'PA' : c.pos.edge && c.pos.mile / world(c.seed).edges[c.pos.edge].miles > .5 ? nodeOf(c, c.pos.to!).st : nodeOf(c).st;

export function makeSurvivor(g: Rng, o: Partial<Survivor> = {}, usedNames: string[] = [], usedProf: string[] = []): Survivor {
  const prof = o.prof || (() => { const f = PROFS.filter(p => !usedProf.includes(p.id)); return g.pick(f.length ? f : PROFS).id; })(); const attr = {} as Record<AttrId, number>; for (const a of ATTRS) attr[a.id] = g.i(2, 5);
  for (const [k, v] of Object.entries(PROF[prof].attr)) attr[k as AttrId] += v!;
  const strength = o.strength || g.pick(Object.keys(STRENGTHS)); let weakness = o.weakness || g.pick(Object.keys(WEAKNESSES)); if (WEAKNESSES[weakness].attr === STRENGTHS[strength].attr) weakness = Object.keys(WEAKNESSES).find(w => WEAKNESSES[w].attr !== STRENGTHS[strength].attr)!;
  attr[STRENGTHS[strength].attr] += 2; attr[WEAKNESSES[weakness].attr] -= 2; for (const a of ATTRS) attr[a.id] = clamp(attr[a.id], 1, 10);
  const nm = NAMES.filter(n => !usedNames.includes(n)); const lk = g.shuffle([...LIKES]);
  return { id: uid('s'), name: g.pick(nm.length ? nm : NAMES), look: g.i(0, 9), age: g.i(19, 67), prof, trait: g.pick(Object.keys(TRAITS)), strength, weakness, hp: 100, food: 90, water: 90, fatigue: 10, stress: 10, morale: 70, attr, xp: Object.fromEntries(ATTRS.map(a => [a.id, 0])) as any, prof2xp: 0, conditions: [], rel: {}, alive: true, joined: 1, kills: 0, likes: lk[0], dislikes: lk[1], ...o, } as Survivor;
}
export const makePart = (def: string, q = 1): Part => ({ id: uid('p'), def, q });
export const makeWeapon = (frame: string, q = 1, o: Partial<Weapon> = {}): Weapon => ({ id: uid('g'), name: FRAME[frame].name, frame, parts: {}, q, cond: 100, level: 1, xp: 0, kills: 0, disables: 0, shots: 0, paint: 'none', history: [], born: 0, ...o });

export interface NewGame { name?: string; seed?: number; mode?: Mode; difficulty?: string; custom?: DifficultyMods; party?: Partial<Survivor>[]; kits?: string[]; vehicle?: string; vehicleName?: string; weapon?: string; start?: string }
export function newCampaign(o: NewGame = {}): Campaign {
  const seed = o.seed ?? (Math.random() * 2 ** 31) | 0; const g = new Rng(seed); const diff = o.mode === 'hardcore' ? 'nohope' : o.difficulty || 'survivor'; const vt = o.vehicle || 'wagon'; const m = o.custom || DIFFICULTY[diff].m; const L = m.loot;
  const names: string[] = [], profs: string[] = []; const party = (o.party || [{}, {}, {}, {}, {}]).map(p => { const s = makeSurvivor(g, p, names, profs); names.push(s.name); profs.push(s.prof); return s; });
  const c: Campaign = {
    v: SAVE_VERSION, id: uid('c'), name: o.name || 'The long way to Rybot\'s', seed, rng: g.i(1, 2 ** 31), mode: o.mode || 'story', difficulty: diff, custom: o.custom, act: 1, hour: 0, created: Date.now(), played: 0, party, memorial: [],
    vehicle: { type: vt, name: o.vehicleName || g.pick(['The Meatball', 'Brenda', 'Old Faithful-ish', 'Dad\'s Pride', 'The Situation', 'Gladys']), fuel: VEH[vt].tank, charge: 100, comp: Object.fromEntries(Object.keys(COMPS).map(k => [k, Math.round(clamp(VEH[vt].rel * 100 + g.r(-6, 14), 40, 100))])), ups: [], dirt: 0 },
    res: { food: 110 * L, water: 90 * L, dirty_water: 0, fuel: 10 * L, medicine: 2, bandages: 6, ammo_light: 60 * L, ammo_shell: 18 * L, ammo_bolt: 14, ammo_heavy: 0, ammo_scrap: 0, scrap: 14, steel: 6, copper: 4, plastic: 4, rubber: 4, glass: 2, circuit: 2, battery: 1, scrip: 40 * L }, freshness: 100, weapons: [], parts: [], items: { i_decoy: 1 }, favRecipes: [],
    pos: { node: o.start || 'burbank', mile: 0 }, pace: 'normal', ration: 'normal', nodes: {}, route: [], weather: 'clear', weatherUntil: 10, alert: {}, flags: {}, eventLog: [], scheduled: [], log: [], radio: [], radioNext: 1, unread: 0, blueprints: ['pneumatic_rifle', 'nail_launcher', 'salvaged_crossbow', 'scrap_launcher', 'long_barrel', 'tuned_receiver', 'padded_stock', 'red_dot', 'extended_mag', 'speed_loader', 'laser_pointer', 'bayonet', 'suppressed_barrel', 'salvage_tagger'], research: [], rp: 0, workshop: 1, jobs: [], codex: {},
    collector: { level: 1, encounters: 0, defeated: 0, next: 24 * 4 + g.r(0, 30), resist: [], trophies: [] }, quests: [], rybot: { level: 1, xp: 0, mood: 70, hp: 100 }, territory: [], achievements: [], endingsSeen: [], noise: 0,
    stats: { miles: 0, rescued: 0, lost: 0, destroyed: 0, disabled: 0, recruited: 0, parts: 0, crafted: 0, fuel: 0, food: 0, states: ['CA'], bosses: [], built: 0, nights: 0, territory: 0, hunts: 0, shots: 0, hits: 0, events: 0, weaponKills: {} },
  };
  const first = o.weapon || 'hunting_rifle'; const w = makeWeapon(first, 1, { origin: true, history: ['Day 1: taken off the garage wall'] }); c.weapons.push(w); if (first !== 'revolver') c.weapons.push(makeWeapon('revolver', 0)); else c.weapons.push(makeWeapon('shotgun', 0));
  c.party[0].weapon = w.id; if (c.party[1]) c.party[1].weapon = c.weapons[1].id;
  for (const s of c.party) for (const [k, v] of Object.entries(PROF[s.prof].kit)) give(c, k, v * .6); (o.kits || []).forEach((k, i) => { for (const [r, v] of Object.entries(KITS[k]?.give || {})) give(c, r, v); if (k === 'hdmi') c.flags.hdmi = 1; });
  for (const s of c.party) for (const t of c.party) if (s !== t) s.rel[t.id] = Math.round(g.r(-5, 25)); for (const k in c.res) c.res[k] = Math.round(c.res[k]);
  nstate(c).visits = 1; nstate(c).activity = 12; say(c, `Packed ${c.vehicle.name}. ${milesLeft(c).toLocaleString()} miles to Rybot's basement.`);
  if (c.mode === 'sandbox') { for (const r of Object.keys(RES)) c.res[r] = Math.max(c.res[r] || 0, 80); }
  return c;
}
export function kill(c: Campaign, s: Survivor, cause: string) {
  if (!s.alive) return; s.alive = false; s.hp = 0; c.stats.lost++; const n = nodeOf(c); const where = c.act > 1 ? 'Tanglwood, PA' : `${c.pos.edge ? 'near ' : ''}${n.name}, ${n.st}`; const g = crng(c);
  const ep = g.pick([`Loved ${s.likes}. Hated ${s.dislikes}.`, 'Called shotgun, and meant it.', 'Still owes everybody gas money.', 'Never once complained. That is a lie.', 'Said the shortcut looked fine.', `Best ${PROF[s.prof].name.toLowerCase()} in the car.`, 'Went out arguing about the radio.']);
  c.memorial.push({ name: s.name, look: s.look, age: s.age, prof: s.prof, cause, day: day(c), place: where, kills: s.kills, epitaph: ep }); say(c, `${s.name} died. ${cause}.`, 'bad');
  for (const o of alive(c)) { const r = o.rel[s.id] || 0; o.stress = clamp(o.stress + 8 + Math.max(0, r) * .2); o.morale = clamp(o.morale - 8 - Math.max(0, r) * .25); if (r > 45 && !o.conditions.includes('grief')) o.conditions.push('grief'); }
  s.weapon = undefined; c.flags.lastDeath = c.hour; if (!alive(c).length && !c.over) c.over = { win: false, ending: 'wipe', h: c.hour };
}
export function hurt(c: Campaign, s: Survivor, n: number, cause: string) { if (!s.alive) return; s.hp = clamp(s.hp - n); if (s.hp <= 0) { if (c.mode === 'sandbox') { s.hp = 10; return; } kill(c, s, cause); } }
export const afflict = (c: Campaign, s: Survivor, k: string) => { if (s.alive && CONDITIONS[k] && !s.conditions.includes(k)) { s.conditions.push(k); say(c, k === 'dysentery' ? `${s.name} has contracted dysentery.` : `${s.name}: ${CONDITIONS[k].name.toLowerCase()}.`, 'bad'); } };
/** Skill by doing. Levels slow down as they climb. */
export function gain(c: Campaign, s: Survivor | undefined, a: AttrId, n: number) { if (!s || !s.alive) return; s.xp[a] += n * (1 + fx(c, 'xp')); const need = 12 + s.attr[a] * 9; if (s.xp[a] >= need && s.attr[a] < 10) { s.xp[a] -= need; s.attr[a]++; say(c, `${s.name}'s ${ATTRS.find(x => x.id === a)!.name.toLowerCase()} is now ${s.attr[a]}.`, 'good'); } }
export const DEFAULT_VEHICLE = VEHICLES[1].id; export { hash };
export function award(c: Campaign, id: string) { if (!c.achievements.includes(id)) { c.achievements.push(id); return true; } return false; }
