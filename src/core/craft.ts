/** Modular weapons: stats, crafting, evolution, salvage economics. */
import type { Campaign, CraftJob, Dict, DmgType, Part, Slot, Stat, Survivor, Weapon, WeaponStats } from './types'; import { best, bestS, fx, gain, give, has, hasUp, makePart, makeWeapon, pay, say, sfx, upFx } from './campaign'; import { clamp, crng, uid } from './rng';
import { AMMO_RECIPES, FRAME, FRAMES, ITEM_RECIPES, LEGENDS, PARTDEF, PARTS, QMUL, QUALITY, RESEARCH, WORKSHOP } from '../data/weapons'; import { COMPS, VUP } from '../data/vehicles'; import { RES } from '../data/basics';
const STATS: Stat[] = ['dmg', 'rate', 'acc', 'recoil', 'crit', 'pen', 'range', 'reload', 'cap', 'heat', 'energy', 'dur', 'noise', 'weight', 'salv'];
const LOWER = new Set(['recoil', 'reload', 'heat', 'energy', 'noise', 'weight']); export const lowerBetter = (s: string) => LOWER.has(s);
/** Pure: same weapon in, same numbers out, whether it is in a hand, on a bench or on a porch. */
export function weaponStats(w: Weapon, s?: Survivor): WeaponStats {
  const f = FRAME[w.frame]; const add: Dict = {}; const efx: string[] = []; let salvAdd = 0;
  for (const p of Object.values(w.parts)) { if (!p) continue; const d = PARTDEF[p.def]; const q = QMUL[p.q]; for (const [k, v] of Object.entries(d.mods)) { const good = LOWER.has(k) ? v < 0 : v > 0; const x = good ? v * q : v * (1.25 - p.q * .12); if (k === 'salv') salvAdd += x; else add[k] = (add[k] || 0) + x; } if (d.fx) efx.push(d.fx); }
  const lv = 1 + (w.level - 1) * .035, ql = [.88, 1, 1.07, 1.14, 1.22][w.q], cd = w.cond < 40 ? .7 + w.cond / 133 : 1; const o = {} as Record<Stat, number>;
  for (const k of STATS) { let v = f[k] as number; const a = add[k] || 0; v = LOWER.has(k) ? v * Math.max(.18, 1 + a / 100) : v * Math.max(.2, 1 + a / 100); o[k] = v; }
  o.dmg *= lv * ql * cd; o.acc = clamp(o.acc * (w.cond < 30 ? .85 : 1) + (s ? (s.attr.sho - 5) * 1.6 : 0), 20, 99.5); o.crit = clamp(o.crit + (s ? s.attr.per * .6 + sfx(s, 'crit') * 100 : 0), 0, 85); o.cap = Math.max(f.cap ? 1 : 0, Math.round(o.cap)); o.salv = clamp(f.salv + salvAdd, 5, 100); if (s) { o.reload *= 1.12 - s.attr.agi * .02; o.recoil *= 1.15 - s.attr.str * .025; o.dmg *= 1 + sfx(s, 'dmg'); }
  const pellets = f.pellets || 1; const mag = o.cap || 99, t = mag / o.rate + (o.cap ? o.reload : 0);
  return { ...o, dmgType: f.dmgType, ammo: f.ammo, pellets, splash: f.splash || 0, chain: (f.chain || 0) + (efx.includes('arc') ? 1 : 0), pull: f.pull || 0, proj: f.proj, fx: [...efx, ...(f.tier === 7 ? [f.id] : [])], dps: Math.round(o.dmg * pellets * (1 + o.crit / 100) * mag / t), burst: false };
}
export const canFit = (w: Weapon, p: Part) => { const d = PARTDEF[p.def], f = FRAME[w.frame]; return f.slots.includes(d.slot) && (!d.classes || d.classes.includes(f.cls)) && d.tier <= f.tier + 2; };
export function fit(c: Campaign, w: Weapon, p: Part) { if (!canFit(w, p)) return false; const d = PARTDEF[p.def]; const old = w.parts[d.slot]; w.parts[d.slot] = p; c.parts = c.parts.filter(x => x.id !== p.id); if (old) c.parts.push(old); return true; }
export function unfit(c: Campaign, w: Weapon, slot: Slot) { const p = w.parts[slot]; if (p) { delete w.parts[slot]; c.parts.push(p); } }
export const weaponXp = (w: Weapon) => 30 + w.level * 26;
export function creditWeapon(c: Campaign, w: Weapon, kills: number, disables: number, xp: number) { w.kills += kills; w.disables += disables; w.xp += xp; c.stats.weaponKills[w.name] = (c.stats.weaponKills[w.name] || 0) + kills + disables; while (w.xp >= weaponXp(w) && w.level < 30) { w.xp -= weaponXp(w); w.level++; if (w.level % 5 === 0) w.history.push(`Reached level ${w.level}`); } }

// ---- crafting
export const shopTier = (c: Campaign) => WORKSHOP[c.workshop - 1].tier;
export const crafter = (c: Campaign) => bestS(c, 'eng');
export const craftSpeed = (c: Campaign) => (.55 + best(c, 'eng') * .09) * (1 + upFx(c, 'craft')) * (c.act > 1 ? 1.4 : 1);
const save = (c: Campaign) => 1 - Math.min(.22, best(c, 'eng') * .014 + fx(c, 'save'));
export const cost = (c: Campaign, d: Dict): Dict => Object.fromEntries(Object.entries(d).filter(([, v]) => v > 0).map(([k, v]) => [k, Math.max(1, Math.round(v * save(c)))]));
export const knows = (c: Campaign, id: string) => (FRAME[id]?.tier === 1) || c.blueprints.includes(id);
export interface Recipe { id: string; kind: CraftJob['kind']; name: string; cost: Dict; hours: number; ok: boolean; why?: string; tier: number }
const need = (c: Campaign, tier: number, bp: string | null): string | undefined => bp && !knows(c, bp) ? 'Blueprint not found yet' : shopTier(c) < tier ? `Needs ${WORKSHOP.find(w => w.tier >= tier)!.name.toLowerCase()}` : undefined;
export function recipes(c: Campaign, kind: 'weapon' | 'part' | 'ammo' | 'item'): Recipe[] {
  const mk = (id: string, k: CraftJob['kind'], name: string, cst: Dict, hours: number, tier: number, bp: string | null, why?: string): Recipe => { const cc = cost(c, cst); const w = why || need(c, tier, bp); return { id, kind: k, name, cost: cc, hours, tier, why: w, ok: !w && has(c, cc) }; };
  if (kind === 'weapon') return FRAMES.map(f => mk(f.id, 'weapon', f.name, f.cost, f.hours, f.tier, f.id, f.tier === 7 && c.act === 1 ? 'Rybot has to build this one in person' : undefined));
  if (kind === 'part') return PARTS.map(p => mk(p.id, 'part', p.name, p.cost, p.hours, Math.max(2, p.tier), p.id)); if (kind === 'ammo') return AMMO_RECIPES.map(a => { const cc = a.cost; const why = c.workshop < a.ws ? `Needs ${WORKSHOP[a.ws - 1].name.toLowerCase()}` : undefined; return { id: a.id, kind: 'ammo' as const, name: `${RES[a.id].name} x${a.n}`, cost: cc, hours: a.hours, tier: a.ws, why, ok: !why && has(c, cc) }; });
  return ITEM_RECIPES.map(a => { const why = c.workshop < a.ws ? `Needs ${WORKSHOP[a.ws - 1].name.toLowerCase()}` : undefined; return { id: a.id, kind: 'item' as const, name: a.name, cost: a.cost, hours: a.hours, tier: a.ws, why, ok: !why && has(c, a.cost) }; });
}
export const evolveCost = (c: Campaign, w: Weapon, to: string) => { const f = FRAME[to]; return cost(c, Object.fromEntries(Object.entries(f.cost).map(([k, v]) => [k, v * .75]))); };
export const evolutions = (c: Campaign, w: Weapon) => { const f = FRAME[w.frame]; const l = [...f.evolves]; if (f.tier >= 5 && f.tier < 7) l.push(...LEGENDS.filter(x => c.blueprints.includes(x))); return [...new Set(l)]; };
export const queueMax = (c: Campaign) => 2 + (hasUp(c, 'workshop') ? 1 : 0) + (c.act > 1 ? 2 : 0);
export function start(c: Campaign, kind: CraftJob['kind'], ref: string, target?: string): string | null {
  if (c.jobs.length >= queueMax(c)) return 'The bench is full'; let cst: Dict = {}, hours = 1, label = ''; const s = crafter(c);
  if (kind === 'weapon' || kind === 'part' || kind === 'ammo' || kind === 'item') { const r = recipes(c, kind).find(x => x.id === ref)!; if (r.why) return r.why; if (!r.ok) return 'Missing materials'; cst = r.cost; hours = r.hours; label = r.name; }
  else if (kind === 'evolve') { const w = c.weapons.find(x => x.id === target); if (!w) return 'No weapon'; const why = need(c, FRAME[ref].tier, ref); if (why) return why; if (FRAME[ref].tier === 7 && c.act === 1) return 'Rybot has to build this one in person'; cst = evolveCost(c, w, ref); if (!has(c, cst)) return 'Missing materials'; hours = FRAME[ref].hours * .8; label = `${w.name} into ${FRAME[ref].name}`; }
  else if (kind === 'upgrade') { const lv = WORKSHOP[c.workshop]; if (ref === 'workshop') { if (!lv) return 'Nothing left to build'; cst = cost(c, lv.cost); hours = lv.hours; label = lv.name; } else { const u = VUP[ref]; if (c.vehicle.ups.includes(ref)) return 'Already installed'; if (c.jobs.some(j => j.ref === ref)) return 'Already on the bench'; if (c.workshop < u.ws) return `Needs ${WORKSHOP[u.ws - 1].name.toLowerCase()}`; if (c.vehicle.ups.length >= slots(c)) return 'No upgrade slots left'; cst = cost(c, u.cost); hours = u.hours; label = u.name; } if (!has(c, cst)) return 'Missing materials'; }
  else if (kind === 'repair') { const w = c.weapons.find(x => x.id === target); if (!w) return 'No weapon'; cst = repairCost(w); if (!has(c, cst)) return 'Missing materials'; hours = 1 + FRAME[w.frame].tier * .4; label = `Repair ${w.name}`; }
  else if (kind === 'copy') { const w = c.weapons.find(x => x.id === target) || c.defense?.structures.find(x => x.weapon?.id === target)?.weapon; if (!w) return 'No weapon'; if (c.act === 1) return 'Rybot does this in his basement'; cst = copyCost(c, w); if (!has(c, cst)) return 'Missing materials'; hours = FRAME[w.frame].hours; label = `Copy of ${w.name}`; }
  pay(c, cst); c.jobs.push({ id: uid('j'), kind, ref, target, hours, hoursLeft: hours, label, by: s?.id }); if (kind === 'copy') { const w = findWeapon(c, target!)!; c.jobs[c.jobs.length - 1].ref = w.frame; } return null;
}
import { VEH } from '../data/vehicles'; export const slots = (c: Campaign) => VEH[c.vehicle.type].slots;
export const findWeapon = (c: Campaign, id: string) => c.weapons.find(w => w.id === id) || c.defense?.structures.find(x => x.weapon?.id === id)?.weapon;
export const repairCost = (w: Weapon): Dict => { const k = (100 - w.cond) / 100, f = FRAME[w.frame]; const o: Dict = { scrap: Math.ceil(4 * k + 1) }; if (f.tier > 2) o.steel = Math.ceil(4 * k); if (f.tier > 3) o.circuit = Math.ceil(3 * k); if (f.tier > 5) o.titanium = Math.ceil(2 * k); return o; };
export const copyCost = (c: Campaign, w: Weapon): Dict => { const o: Dict = {}; const ad = (d: Dict, m: number) => { for (const [k, v] of Object.entries(d)) o[k] = (o[k] || 0) + v * m; }; ad(FRAME[w.frame].cost, 1.5); for (const p of Object.values(w.parts)) if (p) ad(PARTDEF[p.def].cost, 1.4); return cost(c, o); };
export function cancel(c: Campaign, id: string) { const j = c.jobs.find(x => x.id === id); if (!j) return; c.jobs = c.jobs.filter(x => x !== j); let r: Dict = {}; if (j.kind === 'weapon') r = FRAME[j.ref].cost; if (j.kind === 'part') r = PARTDEF[j.ref].cost; if (j.kind === 'upgrade') r = j.ref === 'workshop' ? WORKSHOP[c.workshop].cost : VUP[j.ref].cost; for (const [k, v] of Object.entries(r)) give(c, k, Math.floor(v * .7 * (j.hoursLeft / j.hours))); }
export function quality(c: Campaign, tier: number): number { const g = crng(c); const e = best(c, 'eng') - tier + c.workshop * .5 + (c.act > 1 ? c.rybot.level * .3 : 0); const r = g.f() * 10 + e * .9; return r < 2.2 ? 0 : r < 8.5 ? 1 : r < 12 ? 2 : r < 14.6 ? 3 : 4; }
export function tickJobs(c: Campaign, hours: number, driving = false): string[] {
  const done: string[] = []; if (!c.jobs.length) return done; const sp = craftSpeed(c) * (driving ? hasUp(c, 'workshop') ? .8 : .3 : 1); let h = hours * sp;
  while (h > 0 && c.jobs.length) { const j = c.jobs[0]; const u = Math.min(h, j.hoursLeft); j.hoursLeft -= u; h -= u; if (j.hoursLeft > 1e-6) break; c.jobs.shift(); done.push(finish(c, j)); } return done;
}
function finish(c: Campaign, j: CraftJob): string {
  const s = c.party.find(x => x.id === j.by && x.alive) || crafter(c); gain(c, s, 'eng', 3 + j.hours * .9); let msg = ''; const D = Math.floor((c.hour + 8) / 24) + 1;
  if (j.kind === 'weapon') { const q = quality(c, FRAME[j.ref].tier); const w = makeWeapon(j.ref, q, { born: c.hour, history: [`Day ${D}: built by ${s?.name || 'someone'}`] }); if (FRAME[j.ref].tier === 7) w.history.push('Drawn up by Rybot on a pizza box'); c.weapons.push(w); c.stats.crafted++; msg = `${s?.name} finished a ${QUALITY[q].toLowerCase()} ${FRAME[j.ref].name}.`; }
  if (j.kind === 'part') { const q = quality(c, PARTDEF[j.ref].tier); c.parts.push(makePart(j.ref, q)); msg = `${QUALITY[q]} ${PARTDEF[j.ref].name} is ready to fit.`; }
  if (j.kind === 'ammo') { const a = AMMO_RECIPES.find(x => x.id === j.ref)!; give(c, a.id, a.n); msg = `Made ${a.n} ${RES[a.id].name.toLowerCase()}.`; }
  if (j.kind === 'item') { const a = ITEM_RECIPES.find(x => x.id === j.ref)!; for (const [k, v] of Object.entries(a.give)) give(c, k, v); msg = `${a.name} ready.`; }
  if (j.kind === 'evolve') { const w = findWeapon(c, j.target!); if (w) { const old = FRAME[w.frame], f = FRAME[j.ref]; if (w.name === old.name) w.name = f.name; w.frame = j.ref; w.cond = 100; w.q = Math.min(4, Math.max(w.q, quality(c, f.tier))); w.history.push(`Day ${D}: ${old.name} became ${f.name}`); for (const [k, p] of Object.entries(w.parts)) if (p && !canFit(w, p)) { delete w.parts[k as Slot]; c.parts.push(p); } c.stats.crafted++; msg = `${w.name} is now a ${f.name}. Same weapon, new problems for machines.`; } }
  if (j.kind === 'upgrade') { if (j.ref === 'workshop') { c.workshop++; msg = `${WORKSHOP[c.workshop - 1].name} is set up.`; } else { c.vehicle.ups.push(j.ref); msg = `${VUP[j.ref].name} installed on ${c.vehicle.name}.`; } }
  if (j.kind === 'repair') { const w = findWeapon(c, j.target!); if (w) { w.cond = 100; msg = `${w.name} is good as new-ish.`; } }
  if (j.kind === 'copy') { const w = findWeapon(c, j.target!); const n = makeWeapon(j.ref, w ? Math.max(0, w.q - 1) : 1, { born: c.hour, history: [`Day ${D}: copied by Rybot in the basement`] }); if (w) { n.name = `${w.name} II`; n.paint = w.paint; for (const [k, p] of Object.entries(w.parts)) if (p) n.parts[k as Slot] = makePart(p.def, Math.max(0, p.q - 1)); } c.weapons.push(n); c.stats.crafted++; msg = `Rybot slid a fresh ${n.name} across the pool table.`; }
  say(c, msg, 'good'); return msg;
}
export function dismantle(c: Campaign, w: Weapon): Dict { const f = FRAME[w.frame]; const m = .45 + (c.research.includes('recycling') ? .25 : 0); const out: Dict = {}; for (const [k, v] of Object.entries(f.cost)) { const n = Math.floor(v * m); if (n) out[k] = n; } for (const [k, v] of Object.entries(out)) give(c, k, v); for (const p of Object.values(w.parts)) if (p) c.parts.push(p); c.weapons = c.weapons.filter(x => x.id !== w.id); for (const s of c.party) if (s.weapon === w.id) s.weapon = undefined; if (f.tier > 1 && !c.blueprints.includes(f.id)) c.blueprints.push(f.id); return out; }
export function dismantlePart(c: Campaign, p: Part) { for (const [k, v] of Object.entries(PARTDEF[p.def].cost)) give(c, k, Math.floor(v * (.5 + (c.research.includes('recycling') ? .25 : 0)))); c.parts = c.parts.filter(x => x.id !== p.id); }
export const researchable = (c: Campaign) => RESEARCH.filter(r => !c.research.includes(r.id)).map(r => ({ ...r, why: c.workshop < r.ws ? `Needs ${WORKSHOP[r.ws - 1].name.toLowerCase()}` : r.req && !c.research.includes(r.req) ? `Needs ${RESEARCH.find(x => x.id === r.req)!.name}` : c.rp < r.cost ? `${Math.ceil(r.cost - c.rp)} more research` : undefined }));
export function doResearch(c: Campaign, id: string) { const r = researchable(c).find(x => x.id === id); if (!r || r.why) return false; c.rp -= r.cost; c.research.push(id); for (const b of r.bp || []) learn(c, b); say(c, `Figured out ${r.name.toLowerCase()}.`, 'good'); return true; }
export function learn(c: Campaign, id: string) { if (c.blueprints.includes(id) || (!FRAME[id] && !PARTDEF[id])) return false; c.blueprints.push(id); say(c, `Blueprint: ${FRAME[id]?.name || PARTDEF[id]?.name}.`, 'good'); return true; }
/** Take a machine component apart to learn from it: consumes processors, sensors or exotic parts for research points. */
export const STUDY: Dict = { circuit: 1.2, sensor: 3, processor: 7, optic: 4, servo: 2, power_core: 14, rare_component: 32 };
export function study(c: Campaign, res: string) { if ((c.res[res] || 0) < 1 || !STUDY[res]) return 0; give(c, res, -1); const n = STUDY[res] * (1 + fx(c, 'research') + upFx(c, 'research') + best(c, 'int') * .04); c.rp += n; gain(c, bestS(c, 'int'), 'int', 1); const g = crng(c); if (g.chance(.06 + (res === 'rare_component' ? .3 : 0))) { const p = PARTS.filter(x => !c.blueprints.includes(x.id) && x.tier <= shopTier(c) + 1); if (p.length) learn(c, g.pick(p).id); } return n; }
export const repairPartCost = (k: string) => COMPS[k].cost;
export { STATS };
