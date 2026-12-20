# Research state / Kutatási állapot


## [2026-12-20 · HW-023](research/HW-023/D3313-HW-023.md)

HW-023 · A régi A/B hely az X01 környezetébe esik. Az oldalág és a közös tápút hibája eltérő. A padkárosodás és a hibás alkatrész nem igazolt.

HW-023 · Historical A/B maps near X01. A bypass spur differs from a shared feed. Neither pad damage nor a failed device is established.



## 2026-12-20 · [HW-021](research/HW-021/D3313-HW-021-BOM.md)

62 rekord, ebből 57 képi hely vagy csoport és 5 nem lokalizált jelölt. A korábbi hiányzó X01 helyén most ismeretlen donor van. Az új 062 (IN) jobb vége és a középtű között 0,3 Ω, B és a középtű között OL (200 Ω). A négy R45 mérés B felől történt. A tekercsek folytonossága, X01 értéke és a hiba oka nyitott. A lap maradjon áramtalanítva.

62 records, including 57 image locations or groups and 5 unlocated candidates. Previously missing X01 now holds an unidentified donor. New 062 (IN) right to jack center measured 0.3 Ω, B to center OL (200 Ω). All four R45 measurements were relative to B. Winding continuity, X01 value and root cause remain open. Keep unpowered.

Baseline: 2026-12-19, v0.1.0 (documentary baseline, not a repair release).

## 2026-12-20 — Active state / Aktuális kutatási állapot: HW-007 and HW-008

**Documentary milestone; hardware not repaired.** [HW-007 register](research/HW-007/D3313-HW-007-alkatreszjegyzek.md) provides 61 records (56 photo locations, five unlocalized candidates); [source manifest](research/HW-007/HW-007-SOURCE-MANIFEST.md) states archival limitations. [HW-008](research/HW-008/D3313-HW-008-correlation-research.md) integrates D3313-S TechNotes, AMD family 16h BKDG, Gizmo 2 and PC Engines APU2c comparative schematics, Linux source and community PoE research. [24 candidate edges](research/HW-008/D3313-HW-008-candidate-edges.csv) are not nets.

- Observed SIO: SCH5627-NS; earlier NCT5571D candidate superseded as identification of this observed device.
- Q1 and Q3 MOSFET markings identified; Q2 candidate. C1 marking 560 µF, 2.5 V excludes being directly across higher normal DC voltages; no assigned net. Inductors have provisional values; their actual rails remain open.
- X01 donor is visible but neither original identity, circuit role, donor value/rating nor integrity has been established. Historic A/B orientation and resistance reports remain contradictory. **Power-on remains blocked.**
- The S6 shares the SoC model, but related board documentation does not establish E1 layer stack or copper; independent FT3 reference schematics provide a functional constraint framework only.
- Next: documentary correlation of exact component marks and PCB photo registration, reference-only comparison, seek exact E1 drawings and authorized underside photographs. No new physical tests. Operational FUTRO units, prior BIOS repository and PET-AI-NEXTGEN untouched.

HU: A 19-i táblázatot változatlan történeti alapállapotként őrizzük meg alább; a fenti bejegyzés az aktuális dokumentációs állapot, különösen a korábbi SIO-jelölt és X01 donor tekintetében. Az E1 konkrét tápágai és belső rétegei továbbra sem igazoltak.

## Historical baseline / Történeti alapállapot — 2026-12-19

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

## Active update — HW-009–011 (2026-12-20) / Aktuális állapot

[HW-009](research/HW-009/D3313-HW-009-virtual-reconstruction.md): six-point registration with independent holdout predicts X01 within 7.66 pixels in the comparison photo; occupied two-terminal footprint is strong visual support, not identified original part or copper connection. 44 inductor and 14 MOSFET scenarios, verification script. [HW-010](research/HW-010/D3313-HW-010-constraint-reconstruction.md): conditional ideal CCM computations and evidence graph method; PRISM source pinned, alpha tool not run. [HW-011](research/HW-011/D3313-HW-011-oem-archive-research.md): 2019 Kontron industrial-board acquisition, S4/S6 2020 PDN, proprietary archive-link metadata, Fujitsu E1x official document IDs, E100 spare-part identifier and independent E1 system inventory. No E1 schematic/boardview, exact layer stack, netlist or X01 value obtained. Earlier RT8179A remains unverified; NCT identification for 002 superseded by HW-007 SCH5627-NS photo. No new physical experiments. Evidence E25–E31.

HU: A fotók alapján erős a helyazonosság, de nem igazolt az áramköri funkció. A Kontron S6 archívuma és a Fujitsu E1x azonosítók a célzott dokumentumkutatás prioritásai. A működő gépek érintetlenek; táp alá helyezés tiltott. A hiányzó eredeti alkatrész és donor értéke továbbra is nyitott.

## HW-012 — 2026-12-20 / Current differential diagnosis

[HW-012](research/HW-012/D3313-HW-012-analytical-diagnosis.md): 671 conditional numerical cases, 4 anchors and 11 separately classified role/fault hypotheses. X01 input bypass MLCC leads only if historical A/B map to actual VIN/ground pad pair; output, bootstrap, snubber and other passives remain unresolved. No replacement capacitance or voltage rating identified; mechanical/secondary donor and downstream fault remain distinct. Retained contradiction 0.01–0.02 Ω versus 100 Ω/OL; no proof of original short. Chinese/Russian forum analogues and OEM/IC datasheet evidence differentiated. No physical experiment. HU: X01 bemeneti hidegítés feltételes első jelölt; nincs bizonyított tápág, alkatrészérték, vagy gyökérok; táp alá helyezés tiltott.
