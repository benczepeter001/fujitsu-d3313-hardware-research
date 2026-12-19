# Research state / Kutatási állapot
Baseline: 2026-12-19, v0.1.0 (documentary baseline, not a repair release).

## Active research question / Kutatási kérdés

What prevents the faulty Fujitsu FUTRO S930 D3313-E1 from starting reliably following a sequence of mechanical work, partial firmware recovery and later shutdowns? Which power/control stage first fails under a controlled test?

Melyik áramköri egységben szakad meg először az indítás? A kérdésre jelenleg nincs igazolt válasz. A hiba a hűtő körüli munkát követően jelentkezett, de az időbeli együttjárás önmagában nem ok-okozati bizonyíték.

## Current baseline

| Domain / terület | State / állapot | Evidence |
|---|---|---|
| Model | D3313-E1, GX-424CC, 19 V nominal input | E01,E02 |
| Earlier firmware recovery | POST, Debian boot, original LAN identity restored at historical stage | E03–E07 |
| Later no-start | unresolved; no contemporary power-on experiment conducted on 19 Dec | E08–E12 |
| Missing component | physical location and function not yet reliably reconciled; do not power until resolved | E10,E11 |
| 19 V at one empty pad | historical 18.77–19.21 V, not current validation | E11 |
| 12 V intermediate | documented on S design, not proven on E1 | E13 |
| RT8179A / NCT5571D | candidate ICs; require exact-marking photo | E14,E15 |
| Current schematic and boardview | not found in reviewed public sources | E16 |
| Work on operational units | prohibited | scope rule |

## Next milestone / Következő mérföldkő

M0: collect non-invasive images of the already faulty board (both sides where safely accessible; no heatsink removal for this first pass), board identifier and revision, removed-component location, visible IC markings, DC input and coil regions. Record orientation and redact identifiers. No energized probing until missing component and physical damage have been evaluated. No hypothesis is promoted on the basis of an online photograph alone.

## Open questions / Nyitott kérdések

1. Does the missing part have a verified connection to the DC input, and what was its actual type, value and voltage rating?
2. Which IC and inductor belongs to each converter on this exact revision?
3. Is the previously reported 19 V stable during attempted starts, and is external adapter current capability independently established?
4. Which standby rail and power-enable signal appear before shutdown?
5. Does the thermal behavior reflect normal heat transfer, mounting damage, power or SoC failure? No measured junction temperature was preserved.
6. Did the mSATA fault share a causal mechanism? Treat it as separate until proven otherwise.

No test result in this baseline is a substitute for contemporary instrument evidence. Do not copy all old assistant-generated values as raw observations; use the evidence register.
