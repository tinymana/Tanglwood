# TANGLWOOD

Drive 3,000 miles across machine-occupied America to Rybot 2000's basement in Tanglwood, Pennsylvania. Then defend it. A browser game by Tiny Mana Studios.

- Website: `docs/index.html`, live at https://tinymana.github.io/Tanglwood/ once Pages is on
- Game: `docs/play/`

## Put it online

Settings > Pages > Deploy from a branch > `main`, folder `/docs`. Choosing `/ (root)` also works: the root page forwards to `docs/`.

## Work on it

```
npm install
npm run dev        # http://localhost:5173/ is the website, /play/ is the game (has a debug panel in Settings)
npm test           # rules, saves, crafting, whole campaigns played by bots
npm run simulate -- 20 survivor,apocalypse   # balance report
npm run build      # writes docs/, which is what Pages serves. Commit it
```

There is no server, no account and no paid API. Saves live in the player's browser and can be exported to a file.

| Where | What |
|---|---|
| `src/data/` | Machines, weapons, events, radio lines, places, vehicles, structures. Most tuning and writing happens here |
| `src/core/` | The rules, with no graphics |
| `src/game/` | Phaser scenes: road, hunt, base, basement |
| `src/ui/` | React screens and controls |
| `src/audio/` | Synthesized sound and music |
| `web/` | Website source and the game's HTML page |
| `public/` | Art and icons |
| `tools/art/` | Blender scripts that made the art |

See GAME_DESIGN, ARCHITECTURE, BALANCING, ROADMAP and PROGRESS for the rest.

## Controls

Phone: left thumb moves, right thumb aims, push the aiming stick to its edge to fire. Keyboard: WASD, mouse, Shift sprint, Space dodge, E interact, R reload, 1 to 3 or Q for weapons, F and G for gadgets. Controller: sticks, right trigger fires, left trigger steadies, B dodges, A interacts. On the road: M, C, I, B, V, R, N open the panels and Space drives.
