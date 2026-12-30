/** Every type that lives in a save file. The campaign is one plain JSON object shared by every mode. */
export const SAVE_VERSION = 3;
export type Dict<T = number> = Record<string, T>;
export type AttrId = 'str' | 'agi' | 'int' | 'per' | 'sho' | 'eng' | 'med' | 'sur' | 'lea';
export type DmgType = 'ballistic' | 'electrical' | 'thermal' | 'emp' | 'plasma' | 'corrosive' | 'kinetic' | 'experimental';
export type Slot = 'barrel' | 'receiver' | 'stock' | 'optic' | 'magazine' | 'core' | 'cooling' | 'targeting' | 'special';
export type Biome = 'socal' | 'desert' | 'canyon' | 'mountain' | 'plains' | 'farmland' | 'industrial' | 'south' | 'appalachia' | 'suburb';
export type Pace = 'cautious' | 'normal' | 'fast' | 'reckless';
export type Ration = 'generous' | 'normal' | 'restricted' | 'emergency';
export type Mode = 'story' | 'roadtrip' | 'endless' | 'hardcore' | 'sandbox' | 'daily';

export interface Survivor {
  id: string; name: string; look: number; age: number; prof: string; prof2?: string; trait: string; strength: string; weakness: string;
  hp: number; food: number; water: number; fatigue: number; stress: number; morale: number;
  attr: Record<AttrId, number>; xp: Record<AttrId, number>; prof2xp: number;
  conditions: string[]; rel: Dict; weapon?: string; alive: boolean; joined: number; kills: number; task?: string; likes: string; dislikes: string; downed?: boolean;
}
export interface Memorial { name: string; look: number; age: number; prof: string; cause: string; day: number; place: string; kills: number; epitaph: string }
export interface Part { id: string; def: string; q: number }
export interface Weapon {
  id: string; name: string; frame: string; parts: Partial<Record<Slot, Part>>; q: number; cond: number; level: number; xp: number;
  kills: number; disables: number; shots: number; paint: string; history: string[]; fav?: boolean; locked?: boolean; born: number; origin?: boolean;
}
export interface Vehicle { type: string; name: string; fuel: number; charge: number; comp: Dict; ups: string[]; dirt: number }
export interface MapNode { id: string; name: string; st: string; x: number; y: number; type: string; biome: Biome; miles?: number }
export interface MapEdge { id: string; a: string; b: string; road: string; miles: number; danger: number; quality: number }
export interface NodeState { visits: number; depletion: number; activity: number; faction: string; pop: number; hazard: string; scouted?: boolean; quest?: Quest; traded?: number; stock?: Dict; bossDead?: boolean; lastDay?: number; recruit?: boolean }
export interface Quest { id: string; kind: 'bring' | 'hunt' | 'deliver'; text: string; res?: string; n: number; have: number; species?: string; to?: string; reward: Dict; done?: boolean; from: string }
export interface Position { node: string; edge?: string; to?: string; mile: number }
export interface CraftJob { id: string; kind: 'weapon' | 'part' | 'ammo' | 'evolve' | 'upgrade' | 'research' | 'repair' | 'item' | 'copy'; ref: string; target?: string; hoursLeft: number; hours: number; label: string; by?: string }
export interface LogLine { h: number; t: string; k?: 'bad' | 'good' | 'radio' | 'info' }
export interface RadioMsg { h: number; id: string; from: string; t: string }
export interface Structure { id: string; def: string; x: number; y: number; rot: number; hp: number; level: number; weapon?: Weapon; crew?: string; ammo: number; off?: boolean; build?: number }
export interface DefenseState {
  night: number; phase: 'day' | 'night'; dayHours: number; structures: Structure[]; houseHp: number; power: number; stored: number; nextWave?: WavePlan; allies: { id: string; species: string; hp: number }[];
  breached: number; endless?: boolean; missions: Dict; bestNight: number; blueprints: string[]; lastReport?: NightReport;
}
export interface NightReport { night: number; killed: number; survivedHp: number; losses: string[]; salvage: Dict; topWeapon?: string; topKills?: number }
export interface WavePlan { night: number; budget: number; groups: { species: string; n: number; side: number; at: number }[]; boss?: string; weather: string; hint: string[] }
export interface Territory { id: string; status: 'hostile' | 'contested' | 'ours'; garrison: number }
export interface Stats { miles: number; rescued: number; lost: number; destroyed: number; disabled: number; recruited: number; parts: number; crafted: number; fuel: number; food: number; states: string[]; bosses: string[]; built: number; nights: number; territory: number; hunts: number; shots: number; hits: number; events: number; weaponKills: Dict }
export interface Codex { seen: number; killed: number; disabled: number; analyzed: number; firstDay: number }
export interface Collector { level: number; encounters: number; defeated: number; next: number; resist: DmgType[]; lastPlace?: string; trophies: string[] }
export interface Campaign {
  v: number; id: string; name: string; seed: number; rng: number; mode: Mode; difficulty: string; custom?: DifficultyMods; act: 1 | 2 | 3; hour: number; created: number; played: number;
  party: Survivor[]; memorial: Memorial[]; vehicle: Vehicle; res: Dict; freshness: number; weapons: Weapon[]; parts: Part[]; items: Dict; favRecipes: string[]; tracked?: string;
  pos: Position; pace: Pace; ration: Ration; nodes: Record<string, NodeState>; route: string[]; weather: string; weatherUntil: number; alert: Dict;
  flags: Dict; eventLog: string[]; scheduled: { id: string; at: number }[]; pending?: { id: string; a?: string; b?: string }; log: LogLine[]; radio: RadioMsg[]; radioNext: number; unread: number;
  blueprints: string[]; research: string[]; rp: number; workshop: number; jobs: CraftJob[]; codex: Record<string, Codex>; collector: Collector; quests: Quest[];
  rybot: { level: number; xp: number; mood: number; hp: number }; defense?: DefenseState; territory: Territory[]; stats: Stats; achievements: string[]; over?: { win: boolean; ending: string; h: number }; endingsSeen: string[]; dest?: string; noise: number;
}
export interface DifficultyMods { loot: number; machineHp: number; machineDmg: number; machineSense: number; drain: number; wear: number; events: number; salvage: number }
export interface MachineDef {
  id: string; name: string; cls: 'passive' | 'scout' | 'hunter' | 'military' | 'industrial' | 'rare' | 'boss' | 'ally'; tier: number; hp: number; speed: number; armor: number; sense: number; cone: number; hear: number;
  atk: string; dmg: number; cd: number; range: number; size: number; biomes: Biome[] | 'all'; weight: number; xp: number; rarity: number; salvage: Dict; res: Partial<Record<DmgType, number>>; fly?: boolean; tags: string[]; desc: string; weak: string; phases?: BossPhase[]; arena?: string; state?: string; blueprint?: string;
}
export interface BossPhase { at: number; name: string; attacks: string[]; speed: number; note: string }
export interface FrameDef { id: string; name: string; tier: number; cls: string; dmgType: DmgType; ammo: string; dmg: number; rate: number; acc: number; recoil: number; crit: number; pen: number; range: number; reload: number; cap: number; heat: number; energy: number; dur: number; noise: number; weight: number; salv: number; pellets?: number; splash?: number; chain?: number; pull?: number; charge?: number; proj: number; cost: Dict; hours: number; evolves: string[]; desc: string; special?: string; slots: Slot[] }
export interface PartDef { id: string; name: string; slot: Slot; tier: number; mods: Dict; mul?: Dict; dmgType?: DmgType; cost: Dict; hours: number; desc: string; classes?: string[]; fx?: string }
export type Stat = 'dmg' | 'rate' | 'acc' | 'recoil' | 'crit' | 'pen' | 'range' | 'reload' | 'cap' | 'heat' | 'energy' | 'dur' | 'noise' | 'weight' | 'salv';
export type WeaponStats = Record<Stat, number> & { dmgType: DmgType; ammo: string; pellets: number; splash: number; chain: number; pull: number; proj: number; fx: string[]; dps: number; burst: boolean };
