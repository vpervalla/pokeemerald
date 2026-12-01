# 50.1 Indigo Plateau Pokémon Center

**Arrival.** Door (11,6) of the plateau, arriving at (11,16).

## Map notes

- The nurse (13,10), the Mart clerk (0,7) (ULTRA BALL, GREAT BALL, FULL RESTORE, MAX POTION, REVIVE, FULL HEAL, MAX REPEL), the door guard (5,3) before LORELEI's room (4,1), two POKéMON JOURNALs (22,9), (23,9), stairs to 2F (1,14).

## Story

1. Healed (talking to the nurse across the counter from (13,12)). Saved. Not yet talked to: the NPCs and the journals; 2F not visited.
2. **Rare Candies to L60** (your call, before the Elite Four): 43 of the 50 kept candies, 7 left. Level-up offers: BLASTOISE learned **SKULL BASH** in place of WATER GUN (L55); GENGAR's NIGHTMARE (L53) and CHARIZARD's DRAGON RAGE (L54) were declined; DRAGONAIR **evolved into DRAGONITE** at L55 and learned **WING ATTACK** in place of DRAGON RAGE. (A first try let a move-learn prompt through and GENGAR forgot a move; the Indigo save was reloaded and it was redone by hand at the move levels.)
3. **TMs by the save editor** (`save_edit.py additem 314 1`: a second TM26, since TMs are used up here), then taught from the bag: DRAGONITE **EARTHQUAKE** (over AGILITY) and **DRAGON CLAW** (TM02, over TWISTER); SNORLAX **EARTHQUAKE** (over ROLLOUT); then TM24 added the same way (`additem 312 1`) and GENGAR learned **THUNDERBOLT** over DREAM EATER. Saved as `saves/ethan_level60.sav`.
4. The team: GENGAR (SHADOW BALL, THUNDERBOLT, HYPNOSIS, PSYCHIC), CHARIZARD (WING ATTACK, FLAMETHROWER, SLASH, SMOKESCREEN), BLASTOISE (SKULL BASH, PROTECT, SURF, RAIN DANCE), DRAGONITE (THUNDERPUNCH, WING ATTACK, EARTHQUAKE, DRAGON CLAW; SLAM until step 6), SNORLAX (BODY SLAM, BRICK BREAK, REST, EARTHQUAKE), VENUSAUR (GROWTH, SYNTHESIS, SLEEP POWDER, RAZOR LEAF), all L60.

5. **Restock at the Mart** (clerk (0,7), talked to from (2,7) across the counter; the day's free card pack first): 9 FULL RESTOREs (¥27 000), 16 REVIVEs (¥24 000), 10 FULL HEALs (¥6 000), for 10 FULL RESTOREs, 20 REVIVEs and 10 FULL HEALs in the bag; ¥85 053 left. Saved as `saves/ethan_elite_four_ready.sav`.
6. **THUNDERPUNCH for DRAGONITE** (your request): no TM in Gen 3 and its tutor is in Hoenn, so it was set with the save editor (`save_edit.py move 3 21 9 15`): THUNDERPUNCH in place of SLAM. DRAGONITE: THUNDERPUNCH, WING ATTACK, EARTHQUAKE, DRAGON CLAW. Saved again (`saves/ethan_elite_four_ready.sav`).
