# 04.1 Pokémon League gate (Route 22)

**Arrival.** From Route 22's door (8,5); the north door (7,1) opens on Route 23.

## Map notes

- One room with Pokémon statues; the guard (8,2) checks the BOULDER BADGE. Walking past him at (7,3) triggers the check.
- The guard said "Oh! That is the **DRAGONAIR**! Go right ahead." instead of the badge: **bug 9** (fixed, see below).

## Story

1. With the eight badges: "Oh! That is the BOULDERBADGE! Go right ahead." (after the fix). Saved here as `saves/ethan_league_gate.sav`.

## Bugs

- **Bug 9 (fixed):** the badge guards here and on Route 23 printed a leftover POKéMON name: the port had dropped FireRed's `bufferstdstring STR_VAR_1, STDSTRING_<X>_BADGE` lines (Emerald had no badge std-strings). Added `STDSTRING_BOULDER_BADGE` ... `STDSTRING_EARTH_BADGE` and the 16 lines; see `docs/playthrough_bugs.md`.
