# Architecture

- **One campaign object** (`Campaign` in `src/core/types.ts`) is the whole save. Everything in `src/core` is plain functions over it, no DOM, so tests and bots can play full campaigns in Node.
- **Seeded randomness** (`rng.ts`). The world comes from the seed; `c.rng` advances through play. Same seed and same choices give the same trip.
- **Real-time parts** are also in core: `Hunt` (`hunt.ts`) and `Night` (`defense.ts`) are classes with `step(dt, input)`. Phaser scenes step them and draw what they see.
- **Shared handles** in `src/ui/store.ts`: `G` holds the live campaign, hunt, night and input. Screens subscribe through a version counter; call `bump()` after changing the campaign.
- **Flow** (`src/ui/flow.ts`) is the only place that moves between road, hunt, base and endings.
- **Scene changes are deferred** to a microtask (`src/game/main.ts`). A scene must never be stopped inside its own update.
- **Saves** (`save.ts`) are JSON with `SAVE_VERSION` and step-by-step migrations, stored in IndexedDB: one autosave and five slots, plus file export and import.
- **Data tables** are pipe-separated text parsed at load, so a new machine, event or weapon is a line, not code.
- **Offline**: `tools/postbuild.mjs` writes `docs/sw.js` with every game file. The website does not register it, only the game does.
- **Art pipeline**: Blender through Python (`tools/art`), five rendered directions and four walk frames per machine, the other three directions mirrored.

To add a machine: a line in `machines.ts`, a model in `tools/art/machines.py`, render, done. To add an event: a block in `events.txt`; the test suite checks its syntax and that it always has a choice anyone can take.
