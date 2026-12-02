# 49 Victory Road

**Arrival.** From Route 23 (5,28), arriving on 1F at (11,20). Exit from 2F (48,12) to Route 23 (18,28).

## Map notes

- Three floors of Strength puzzles. Each floor has rock barriers that its on-load script puts up until a boulder is pushed onto the floor switch; leaving for Route 23 resets the switches. STRENGTH (a wild MACHOP "lends a hand") wears off at every map change: face a boulder and press A again.
- Wild: GEODUDE, ONIX, MACHOP, MACHOKE, ZUBAT, GOLBAT, MAROWAK, SANDSLASH (1F, 3F), ARBOK and PRIMEAPE (2F), L32-46. They hit the frailer members hard: two REVIVEs a floor at first.
- **1F:** boulder (7,18) onto the switch (20,16) opens the ledge (12,14); the top row (TM02, RARE CANDY) is reached from the platform's east side at (17,3), pushing the boulder (16,3) two tiles left, then up from (14,4); hidden FULL RESTORE (16,1) (from (17,1)) and ULTRA BALL (12,12) (from (12,11)); the ladder (3,2) goes to 2F.
- **2F:** switch 1 (2,19) takes the boulder (6,17) and opens (13,10); switch 2 (14,19) takes the boulder that drops from 3F's hole (it lands at (33,19); push it 19 tiles left) and opens (33,16); the DOUBLE-EDGE tutor (40,9) is in the pocket under 3F's stairs (37,10), with the exit (48,12); DAWSON (7,4) and the GUARD SPEC (17,6) are in the corner under 3F's west ladder (5,2).
- **Back in from the exit side** there is no way to DAWSON: the exit pocket of 2F only joins a small pocket of 3F (the stairs (37,10)). The way is the front door again; leaving for Route 23 resets the switches and the boulders (the moved positions are not kept across map changes), so the puzzles are done again.
- **3F:** the boulder (32,5) pushed up, 21 tiles left, then down onto the switch (7,7) opens (12,12); the boulder (33,18) pushed right into the hole (34,18) drops to 2F; the hole itself drops the player to 2F (34,19); RAY & TYRA (38,13)/(39,13) are a double battle.

## Story

1. **1F**: the switch (bug 10 found and fixed, see below), NAOMI (she walked over to fight), TM02 DRAGON CLAW, ROLANDO, the hidden ULTRA BALL and FULL RESTORE, the RARE CANDY (the first try pushed the boulder too far and boxed the ball in: up the ladder and back down resets the boulder). Caught **SANDSLASH** (8 ULTRA BALLs, BLASTOISE's WATER GUN to weaken it) and **MAROWAK** (5). Saved `saves/ethan_victory_road_1f.sav`.
2. **2F**: switch 1; TM37 SANDSTORM; DAISUKE; the FULL HEAL; a MAX REPEL against the wild battles; NELSON (his HYPNO knocked GENGAR out), VINCENT (he walks a loop), GREGORY; TM07 HAIL. Switch 2 needed the 3F hole: boulders falling through holes were missing from the port too (**bug 11**, fixed). Saved `saves/ethan_victory_road_2f.sav` before the fix.
3. **3F**: the switch; TM50 OVERHEAT; COLBY, CAROLINE (saved `saves/ethan_victory_road_3f.sav`), ALEXA, GEORGE; VENUSAUR learned **SYNTHESIS** in place of POISONPOWDER (your choice); the MAX REVIVE; caught **GOLBAT**; the boulder into the hole; RAY & TYRA (NIDOQUEEN, NIDOKING; BLASTOISE's SURF was out of PP, WATER GUN and FLAMETHROWER did it).
4. Back to 2F through the hole: the dropped boulder onto switch 2. Up the ladder (36,17), down 3F's stairs (37,10) into the tutor's pocket: the DOUBLE-EDGE tutor's offer was declined (cancelled at "Teach which POKéMON?"; "I'll teach you the technique anytime"). Exit (48,12).

5. **After the Hall of Fame, for DAWSON** (your request): FLY to VIRIDIAN, Route 22, the gate, Route 23 by SURF to the front door; 1F switch and ladder, 2F switch 1 and the stairs (34,9), 3F west along the top to the ladder (5,2), down into the corner. POKéMANIAC **DAWSON** (CHARMELEON, LAPRAS, LICKITUNG L40): BLASTOISE's SURF and GENGAR's THUNDERBOLT, ¥2 400. "If you can get through here, you can go meet the ELITE FOUR." The **GUARD SPEC.** (17,6) in the same corner. Every trainer and item of Victory Road done. Saved as `saves/ethan_dawson.sav`.

## Bugs

- **Bug 10 (fixed):** the floor switches did nothing: `MB_STRENGTH_BUTTON` and FireRed's `HandleBoulderActivateVictoryRoadSwitch` were never ported.
- **Bug 11 (fixed):** a boulder could not fall through a hole: FireRed's `HandleBoulderFallThroughHole` and the reveal flags (stored in the boulders' `trainer_type`) were missing (Victory Road 3F, Seafoam Islands).
