# Balancing

Numbers come from bots playing the real rules (`npm run simulate`, `tests/basebot.ts`). Bots do not plan ahead, so a thinking player should do better.

| Check | Latest result |
|---|---|
| Survivor, road trip | 5 of 5 arrived, about 21 days, 1.6 people lost, 20 hunts |
| Apocalypse, road trip | 3 of 6 arrived, 3.8 lost |
| Survivor, nights held by a naive builder | falls between night 12 and night 17 (5 seeds) |

These samples are small. Run more seeds before a big change.

## Dials

- `DIFFICULTY` in `src/data/basics.ts`: loot, salvage, machine health, damage, senses, hunger, wear, event rate.
- `planWave` in `src/core/defense.ts`: night budget is `26 + 12.5n + 0.62n^2`, plus up to 30 for how good your weapons are.
- `hurt` in `src/core/hunt.ts`: a single hit over 42 is softened outside No Hope, and there is a 0.4 second grace after a heavy hit.
- Bosses wait 4.5 seconds before their first attack.
- Three breaches end a story defense.
