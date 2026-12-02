# 01.3 Oak's Lab

**Arrival.** Door (16,13), south-east of town (map PalletTown_ProfessorOaksLab).

## Map notes

- PROF. OAK at (6,3) (talk from (6,4)), his aides ("I study POKéMON as PROF. OAK's AIDE."), computers, books and the POKéDEX machines (not read: OAK stood in the planner's way).

## Story

1. OAK walks the player in. BLUE is waiting: he has already taken SQUIRTLE; RED took CHARMANDER and LEAF BULBASAUR early in the morning. OAK has one more POKéMON, a wild one that chewed on the power cables: **PIKACHU, L5** (THUNDERSHOCK, GROWL; Lonely, 19 HP, stats 12/7/11/10/14). ![Lab](img/01_lab_entry.png) ![Pikachu](img/01_pikachu_received.png)
2. The nickname prompt (YES/NO): answered NO. ![Nickname](img/01_nickname_prompt.png)
3. **Second visit, with OAK'S PARCEL** (from the [Viridian Mart](03_viridian_city--mart.md)): "Oh, ETHAN! How is my old POKéMON?", he takes the parcel (a custom POKé BALL) and BLUE arrives. ![Parcel](img/01_parcel_delivered.png)
   - OAK gives the **POKéDEX** to ETHAN and BLUE ("a high-tech encyclopedia, it records data on POKéMON you've seen or caught"). ![Dex](img/01_pokedex_received.png)
   - He gives **five POKé BALLS** ("you must catch them to obtain complete data"). ![Balls](img/01_pokeballs_received.png)
   - He explains catching; BLUE: "I'll borrow a TOWN MAP from my sis!" and leaves. Setting `VAR_MAP_SCENE_VIRIDIAN_CITY_OLD_MAN` to 1 here is what lets the old man in Viridian teach catching.
4. Return visit (after the Boulder Badge): OAK rates the Pokédex: "The amount of progress you've made on your POKéDEX is: 15 POKéMON seen and 7 POKéMON owned. PROF. OAK's rating: ...".

- **The NATIONAL POKéDEX** (after the Hall of Fame, 76 owned): talking to OAK only rated the POKéDEX at first: **bug 12** (his check reads a FireRed world-map flag the port never set; fixed). Then: "Ah, now this is excellent! ETHAN, I have another important favor to ask of you..." BLUE barges in, OAK takes both POKéDEX units: "ETHAN's POKéDEX was upgraded!" Saved as `saves/ethan_national_dex.sav`.
