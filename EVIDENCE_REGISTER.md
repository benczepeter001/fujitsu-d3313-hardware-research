# Evidence register / Bizonyítéknyilvántartás


## [2026-12-20 · HW-023](research/HW-023/D3313-HW-023.md)

E39 · HW-007 P3 → P2, 10 landmarks, 25.6 px residual, HW-022 readings / mérések · OBS + HYP

HW-023 · A régi A/B hely az X01 környezetébe esik. Az oldalág és a közös tápút hibája eltérő. A padkárosodás és a hibás alkatrész nem igazolt.

HW-023 · Historical A/B maps near X01. A bypass spur differs from a shared feed. Neither pad damage nor a failed device is established.



## 2026-12-20 · [HW-021](research/HW-021/D3313-HW-021-BOM.md)

E38 · HW-013 (Maxwell MX-25304) + HW-007, HW-014–020 · OBS / HYP · No new experiment / Új kísérlet nélkül

62 rekord, ebből 57 képi hely vagy csoport és 5 nem lokalizált jelölt. A korábbi hiányzó X01 helyén most ismeretlen donor van. Az új 062 (IN) jobb vége és a középtű között 0,3 Ω, B és a középtű között OL (200 Ω). A négy R45 mérés B felől történt. A tekercsek folytonossága, X01 értéke és a hiba oka nyitott. A lap maradjon áramtalanítva.

62 records, including 57 image locations or groups and 5 unlocated candidates. Previously missing X01 now holds an unidentified donor. New 062 (IN) right to jack center measured 0.3 Ω, B to center OL (200 Ω). All four R45 measurements were relative to B. Winding continuity, X01 value and root cause remain open. Keep unpowered.


Baseline 2026-12-19. Values from older records are not fresh measurements. Raw historical photographs, instrument logs, and original SPI binaries were not re-examined during this hardware baseline. The former repository is read-only prior work; its README and source list were fetched from GitHub.

| ID | Evidence and provenance / Adat és forrás | Class / osztály | Interpretation and limitation / értelmezés |
|---|---|---|---|
| E01 | D3313-E1/E1x, AMD GX-424CC; original R1.10.0 reported Oct 17/19/22; prior public project S01 | REPORTED + DOCUMENTED-PRIOR | identity established at family level; exact PCB revision open |
| E02 | Fujitsu D3313-E nominal 19 V ±10%, 2015 manual S02 | OFFICIAL | no blanket permission for 12 V input from S variant |
| E03 | two equal 8,388,608-byte acquisitions; preserved SHA-256 7e138da4b68fb7c86dbd841631d6d60937af2ea109297a51476610c8f01e3603, S01 §§5–6 | DOCUMENTED-PRIOR | not recalculated here; not the current chip contents |
| E04 | R1.16.0 official comparison ROM SHA-256 1e51b1392a291cec24575170f5527fe541048463366d2fa541e90a93ea371f59; 127/128 64 KiB blocks match; 0x440000–0x44FFFF differs; S01 §§7–10 | DOCUMENTED-PRIOR | structural match does not prove electrical operation |
| E05 | recovery media and J5–6; long-long-short-short; POST, Debian boot returned, S01 §§13–15; Oct 23 historical summary | DOCUMENTED-PRIOR | exact first-success timestamp not settled; not evidence of present state |
| E06 | generic OEM MAC field all FF, runtime MAC anomaly, Realtek tools found no usable EEPROM, eFuse write count 0, S01 §§16–25 | DOCUMENTED-PRIOR | specimen-specific; no eFuse write performed |
| E07 | verified selective OEM 64 KiB restore and original LAN identity returned, S01 §§26–32 | DOCUMENTED-PRIOR | successful experiment in former phase, not universal |
| E08 | Oct 16–29 reports: repaste, short-lived operation/shutdown, blue LED pulsing and faint repeated sound, no POST; displaced backplate/rubbing/pressure mentioned Oct 24 | REPORTED + RECOLLECTION | chronology reconstructed; mechanical causation not proved |
| E09 | adapter unloaded 19.33 V; earlier 5 V USB; later input resistance 1.04 kΩ (Dec 19 summary S12) | RECOLLECTION | condition, probes and instrument raw data unavailable, not proof of load behavior |
| E10 | Oct 29 historical assistant summary: brown part near mounting hole, estimated 1210, warming; reported post-removal start; pad/housing 0.01–0.02 Ω vs other OL; Dec 19 report instead 0.1 kΩ = 100 Ω and other OL; housing–hole 0.08 Ω | RECOLLECTION, CONFLICT | do not merge discrepant readings; part role, value, exact pad and ground unverified; instrument mode mismatch possible |
| E11 | Nov 5 user report: pads A=0 V, B=18.77/19.21 V; rail did not collapse during repeated sound | REPORTED | indicates likely input-side circuit, not proof of part function or entire power supply health; reconcile with photo |
| E12 | unresolved 4R7 coil access; historical later shutdown while heatsink felt hot; no quantified temperature | RECOLLECTION | inductance marking alone does not identify a rail |
| E13 | D3313-S TechNotes p38 12 V intermediate, 5 V/3.3 V/core; p63 sensors; S04 | RELATED | not schematic for E1 |
| E14 | RT8179A identified on D3313-S4 by GECID; Richtek datasheet S05/S06 | RELATED + OFFICIAL (IC only) | confirm actual E1 part marking before use |
| E15 | NCT5571D mentioned for D3313 family S09/S10 | RELATED | no verified E1 installation or full trustworthy pinout |
| E16 | exact boardview, schematic or documented same-fault component repair not found in initial multilingual search | OPEN | not claim of nonexistence |
| E17 | S920 E1 photo gallery and parts catalog listing E100 in both S920 and S930, S03/S11 | SECONDARY | exact PCB revision and readable component markings remain unverified |
| E18 | 16 GB mSATA recognition issue persists in former project, S01 §34 | DOCUMENTED-PRIOR | separate fault until causally connected |

## Earlier repo provenance (Git blob identifiers, not commit SHAs)

English README: 60a20f3b44a69ec3f23126fad1d8364ab68bdacc; Hungarian README: fb1435504f8288a8ee9130519da44b446bf169ff; SOURCES.md: cdd9a4449714ab40a16374ccb3081bfe11d66534. Read-only retrieval recorded on 2026-12-19; no earlier repo alteration. Blob SHAs establish exactly which documents were examined, not that every claim in them was independently reproduced.

## Correction policy

The 19 December initial diagnostic summary omitted the 5 November direct historical report; the current baseline integrates it without overwriting the older chronology. The earlier conclusion that the 19 V source was wholly “fine” is narrowed to the reported point during the reported interval. Likewise, a successful start after part removal does not identify a faulty capacitor. Full repair is not established.

## 2026-12-20 append-only evidence / Új bizonyítéki bejegyzések

| ID | Evidence and provenance / Adat és forrás | Class / osztály | Interpretation and limitation / értelmezés |
|---|---|---|---|
| E19 | [HW-007](research/HW-007/D3313-HW-007-alkatreszjegyzek.md), 61 numbered records, including SCH5627-NS marking | OBS/DOCUMENTED-PRIOR | 56 photo locations, five unlocalized candidates; not 61 distinct identified parts. NCT5571D rejected as identity of 002. |
| E20 | HW-007 Q1 BSC0902NSI, Q3 BSZ065N03LS marks; C1 560 µF 2.5 V mark; Q2 conditional | OBS + part datasheets | Ratings are not measured; no connection between C1 and X01 established. |
| E21 | D3313-S TechNotes p38, S6 CPU model; AMD BKDG 52740 §2.5; HW-008 R02/R05 | RELATED / OEM-SoC | 12 V intermediate only S design; VDD/VDDNB functional domains, no E1 trace. Six-layer S documentation not E1 stack-up. |
| E22 | Gizmo 2 Rev D sheets 4–5,22–25 and PC Engines APU2c rev 2C sheets 14–16, HW-008 R03/R04 | RELATED, manufacturer design drawings | Independent comparative power-domain and dependency references, different boards/SoC variants. No copying pins or timing. |
| E23 | Linux SCH5627 source and Krysio PoE community evidence, HW-008 R07/R08 | SOFTWARE/SECONDARY | SCH5627 channel labels not E1 wiring; PoE 19 V report from unspecified variant, no authorized powering. |
| E24 | [HW-008](research/HW-008/D3313-HW-008-correlation-research.md), calculation and 24 candidate edges | INFERRED/OPEN | Alternative converter models; assumed frequencies; no confirmed electrical endpoints. |

HU: A donor értéke, eredeti X01 alkatrész és táphálózata továbbra is nyitott. A 19-i és novemberi méréseket nem minősítettük újra méréssé. Fizikai beavatkozás nem történt.

## HW-009–011 additions (2026-12-20)

| ID | Evidence / Forrás | Class | Limitation / Korlát |
|---|---|---|---|
| E25 | [HW-009](research/HW-009/D3313-HW-009-virtual-reconstruction.md), six photographic landmarks and held-out X01, 7.66 px residual | OBS/PHOTO-REGISTRATION | Occupied homologous footprint; cannot prove capacitance or net / nem igazolja az értéket, hálózatot |
| E26 | HW-009 44 inductor, 14 MOSFET cases and script | MODEL | Conditional, not measured / feltételes |
| E27 | [HW-010](research/HW-010/D3313-HW-010-constraint-reconstruction.md), PRISM 9189c87 README and published method | METHOD | Two-layer optical pipeline, not E1 buried layers; not executed |
| E28 | HW-010 ideal CCM, capacitor and resistance calculations | MODEL | Unknown real L/f/load/ESR; historical resistance reports incompatible |
| E29 | [HW-011](research/HW-011/D3313-HW-011-oem-archive-research.md), K01–K05 Kontron acquisition, EOL PDN, archive metadata | OEM / INDEX | S4/S6 only; E1 transfer not proven; archive file not retrieved |
| E30 | HW-011 K06–K10 Fujitsu E1x index, system datasheet, Spanish spare catalogue | OEM / DISTRIBUTOR | E100 service part, not electrical BOM |
| E31 | HW-011 K11 independent 2026 E1 system diagnostic and K12 family wiki | SECONDARY / OBS | Third-party inventory only; PCIe link specific to system, NCT claim not validated on E1 |

## HW-012

| ID | Evidence / Forrás | Class | Limitation |
|---|---|---|---|
| E32 | [HW-012](research/HW-012/D3313-HW-012-analytical-diagnosis.md) S01, Scribd TechNotes S v1.4 and drive power connector | OEM-origin mirror | Same S-series document; no E1 transfer |
| E33 | HW-012 S05–S08 Chinese/Russian case reports | SECONDARY / anecdote | Other boards, no confirmed common root cause |
| E34 | HW-012 S02–S04, S12–S19 datasheet and model equations | OEM / METHOD | Functional analogues only; not E1 wiring |
| E35 | 671 scenario rows and 4 numerical anchors | MODEL | Conditional, no physical validation |
| E36 | 11 role/fault hypotheses matrix | HYP/OPEN | No statistical probabilities; no X01 value, net or fault proof |
| E37 | Badcaps/Elektrotanya and Spanish forum searches | NEGATIVE/SECONDARY | Index limited, cannot infer absence of source |

