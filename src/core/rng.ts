/** mulberry32. The state is a single integer kept in the save, so a seed replays exactly. */
export function next(state: number): [number, number] {
  state = (state + 0x6d2b79f5) | 0; let t = Math.imul(state ^ (state >>> 15), 1 | state);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return [((t ^ (t >>> 14)) >>> 0) / 4294967296, state];
}
export class Rng {
  constructor(public s: number) {}
  f() { const [v, s] = next(this.s); this.s = s; return v; }
  r(a: number, b: number) { return a + this.f() * (b - a); }
  i(a: number, b: number) { return Math.floor(this.r(a, b + 1)); }
  chance(p: number) { return this.f() < p; }
  pick<T>(a: readonly T[]): T { return a[Math.floor(this.f() * a.length)]; }
  weighted<T>(a: readonly T[], w: (t: T) => number): T { let tot = 0; for (const x of a) tot += w(x); let r = this.f() * tot; for (const x of a) { r -= w(x); if (r <= 0) return x; } return a[a.length - 1]; }
  shuffle<T>(a: T[]): T[] { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(this.f() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
}
/** Campaign-bound rng: advances c.rng so results survive save and load. */
export const crng = (c: { rng: number }) => { const r = new Rng(c.rng); const f = r.f.bind(r); r.f = () => { const v = f(); c.rng = r.s; return v; }; return r; };
export const hash = (s: string) => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h | 0; };
export const clamp = (v: number, a = 0, b = 100) => v < a ? a : v > b ? b : v;
let uidN = 0; export const uid = (p = 'x') => p + (Date.now() % 1e9).toString(36) + (uidN++).toString(36) + Math.floor(Math.random() * 1296).toString(36);
