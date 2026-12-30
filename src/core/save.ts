/** Versioned saves. IndexedDB in the browser; export and import as a file. */
import type { Campaign } from './types'; import { SAVE_VERSION } from './types';
export const MIGRATIONS: Record<number, (c: any) => any> = {
  1: c => ({ ...c, items: c.items || {}, rp: c.rp || 0, v: 2 }),
  2: c => ({ ...c, collector: c.collector || { level: 1, encounters: 0, defeated: 0, next: (c.hour || 0) + 96, resist: [], trophies: [] }, territory: c.territory || [], endingsSeen: c.endingsSeen || [], v: 3 }),
};
export function migrate(raw: any): Campaign { if (!raw || typeof raw !== 'object' || !raw.party || !raw.seed) throw new Error('This is not a TANGLWOOD save'); let c = raw; while ((c.v || 1) < SAVE_VERSION) { const m = MIGRATIONS[c.v || 1]; if (!m) throw new Error('No migration from version ' + c.v); c = m(c); } if (c.v > SAVE_VERSION) throw new Error('This save is from a newer version of the game'); return c as Campaign; }
export const serialize = (c: Campaign) => JSON.stringify(c); export const deserialize = (s: string) => migrate(JSON.parse(s));
export const toFile = (c: Campaign) => JSON.stringify({ game: 'TANGLWOOD', saved: new Date().toISOString(), campaign: c }); export const fromFile = (t: string) => { const j = JSON.parse(t); return migrate(j.campaign || j); };
