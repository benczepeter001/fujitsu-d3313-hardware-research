# D3313-HW-009 — Virtuális elektromos rekonstrukció: X01 fényképi megfeleltetése és tápfokozat-korlátok
# Virtual electrical reconstruction: X01 photo registration and power-stage constraints

**2026-12-20 | Documentary work only | Specimen: failed D3313-E1 / GX-424CC.** Baseline HW-007/008, draft branch. This does not constitute a boardview, E1 netlist, a repair or authorization to energize.

## 1. Fő felfedezés / Principal finding

HU: A HW-007 már felsorolta a szlovák gyűjtő szétbontási galériáját; a korábbi fázisban azonban a revízió- és alkatrész-egyezés nem volt ellenőrizve. Most az eredeti felbontású fotókat ténylegesen letöltöttük és vizuálisan ellenőriztük. A szerző saját leírása D3313-E1, S26361-D3313-E1, GX-424CC, R1.10.0, bár a házat S920-nak nevezi. A panelcímkén D3313-E1 jellegű felirat látszik; pontos assembly/BOM revízió azonossága nem bizonyított. Nem két független tanú a két, hasonló konfigurációt felsoroló blog: azonos szerző/gép lehetséges. **Új eredmény a tényleges, reprodukálható fotó-összevetés, nem a galéria első megtalálása.**

EN: HW-007 already listed the Slovak disassembly gallery but had not verified the component-level match. Full-resolution originals were retrieved and inspected in this round. The author reports D3313-E1, S26361-D3313-E1, GX-424CC and R1.10.0, despite describing the chassis as S920. The PCB label is consistent with D3313-E1; identical assembly/BOM revision is not proved. The two similar blogs may describe the same computer and are not independent witnesses. **The new result is validated visual correspondence, not first discovery of the gallery.**

### X01: independent reference specimen / Összehasonlító példány

HU: A saját HW-007 P2 fotón (1152×1536 px) a X01 jelenlegi donor a 033, a Q1 029, Q2 030, két szomszédos alkatrész 034/035, két C2 melletti alkatrész 040/041. A külső 2904×3288 px fotón (G01) ugyanez a geometriai mintázat: a szögben álló R45, C1, nagy és kis MOSFET-tok, barna alkatrészpár, furat, fekete C2 és a másik barna pár együtt azonosíthatók. A csavarfurat feletti, Q2 alatti helyen a külső lap **épnek látszó, jelöletlen, barna, két fémvégű SMD elemet** mutat. A fotó nem bizonyít belső anyagot, kapacitást, feszültségtűrést, ESR-t, polaritást vagy valódi működőképességet.

EN: The owner P2 image and G01 share the angled R45, C1, large and small FET packages, paired brown parts, mounting hole, black C2 and a second pair. Above the mounting hole and below Q2 the reference specimen shows an apparently intact unmarked brown two-terminal SMD component. This demonstrates a plausible occupied footprint, not its material, capacitance, rated voltage, ESR, polarity, electrical health or net role. No raw third-party identifiers are transcribed or copied into the public repo.

### Független geometriai ellenőrzés / Held-out geometric check

Six manually estimated homologous landmarks (029,030,034,035,040,041) were fitted with an unconstrained 2D affine least-squares model; X01 deliberately excluded. Source coordinates = HW-007 P2 original pixel register; reference coordinates = G01 full image, no resizing (for local viewing inspected rectangle x=0, y=1770, width=950, height=900). Origin top-left. Values are manual estimates, not calibrated metrology; perspective, component height, annotation placement and different board lots limit accuracy.

```
u = 0.356166*x + 0.014689*y + 47.206909
v = -0.016731*x + 0.368473*y + 1979.592007
```

| Landmark | Fit residual (reference px, approximate) |
|---|---:|
| 029 | 2.84 |
| 030 | 3.54 |
| 034 | 4.07 |
| 035 | 4.86 |
| 040 | 6.35 |
| 041 | 3.17 |
| 033 (held out) | 7.66 |

X01 owner point (296,788) predicts (164.21,2265.00) in full G01. Visible two-ended brown element centre estimated (170,2270). Distance ≈7.66 reference px. Approximate, not evidence of sub-10-pixel metrological precision; all landmarks hand-picked, same photograph, no random validation sample. Distinct from the adjacent 034/035 group. The raw reference pixels, link and SHA-256 are listed below; [photo-registration.csv](D3313-HW-009-photo-registration.csv) is reproducible with the supplied model code. **Photographic correspondence: strong; actual net: OPEN.** No pad assignment or exact component dimensions from this fit.

HU: Ez korábban nem volt meg: X01 környezetének hat független illesztési pontjából megbecsült helye ugyanoda esik, ahol külső példányon alkatrész látszik. Ezzel az eredeti, kétvégű, MLCC-szerű passzív alkatrész hipotézise erősödik, de az értéke és a bekötése nem ismert. Az 1210 tokot nem tekintjük méretméréssel megerősítettnek.

## 2. További vizuális korrelációk / Additional photographic observations

| HW-007 | External G01/G02 visible result | Classification / limitation |
|---|---|---|
| 001 | G02 exposed AMD die/package, OPN-like marking GE424CIXJ44JB consistent with GX-424CC | external photo, specimen mark obscured; no individual identifier reproduced |
| 003/004 | Two R45 inductors, one angled, other rectangular; G01 markings R45 / 1603 | strong location and marking correspondence; different production codes vs own 1722, no phase/output proof |
| 005 | G01 near white drive connector, between SoC/006 and 3R3 zone: **2R2** marking on small coil-like part | provisional 2.2 µH candidate for location 005; own mark unreadable, confirm homologous footprint; adjacent separate grey part not merged |
| 006/007 | Two R47 near SoC/mSATA and SIO/memory respectively | strong geometric correspondence; distinct outputs not proved |
| 008/009 | Two marked 3R3 / 1603 | strong geometry; own 1724, not necessarily supplier-identical |
| 010/013 | DR125-220 and immediately adjacent QFP package | external corroboration; IC marking unreadable; no wired relationship claimed |
| 024/032 | C1 is near/between R45 pair; own P1 red-top can at this position matches P2 context after rotation | probable duplicate record (same physical capacitor), not separate count; retain both IDs until formal cross-image match |
| 027 | G02 another near-SoC can marked 560 2.5V, distinct from R45-adjacent can also marked 560 2.5V | two distinct capacitors on reference board, strengthens low-voltage cluster; own 027 rating unknown |
| 029–031/046 | G02 legible 0902NSI and adjacent 065N03L-like device; G01 power-stage arrangement matches | package family external corroboration; do not map G02 exact FET to Q1 without orientation; Q2 identity still provisional |
| 019 | reference coin cell CR2032-like marking | do not assign own battery rating without own label |
| 020,021 | jack and push switch at equivalent corners; visible silkscreen LVDS/5V 3V near unpopulated footprints | labels are not test pads or proof those functions are populated |

HU: A két R45 és a 2.5 V-os kondenzátorok topológiája a mag-/NB-tápkör hipotézisével összhangban van. A saját X01 a közös cluster által feltételezetten 19 vagy 12 V-os bemeneti, 1 V körüli kimeneti vagy kapcsolóvezérlési csomópontok között lehet; a közelben lévő C1 nem teszi az X01-et automatikusan alacsony feszültségűvé. Az azonos elrendezés eltérő alkatrészszínt és gyártási kódot mutat, tehát a gyártói BOM több beszállítót/revíziót is engedhetett (hipotézis).

EN: The R45 pair and 2.5 V capacitors are consistent with low-voltage CPU/NB stage hypotheses; nearby X01 might still belong to an input branch, output, or gate/boot/snubber network. Different top colors and date-like codes show that visual similarity does not ensure identical BOM.

## 3. MOSFET-szerepkörök számszerűen / Quantified MOSFET role constraints

Manufacturer F01/F02 distinguish BSC0902NSI (Q1, identified) and BSZ065N03LS (Q3, identified; Q2 candidate). Both 30 V N-channel. At VGS=4.5 V maximum RDS(on) 3.7 vs 8.6 mΩ; typical gate charge 12.2 vs 5.2 nC. Q1's integrated Schottky-like diode and intended synchronous-converter use favour a low-side rectifier **as a design hypothesis**, not physical connectivity. At 10 V max RDS(on) 2.8 vs 6.5 mΩ, typical gate charge 24 vs 10 nC; not actual board gate voltage. The 100/49 A product numbers are controlled-case ratings, not board current; Q1 datasheet also lists 23 A at specific PCB ambient cooling/10 V.

For a hypothetical synchronous buck, ignoring ripple and switching loss, D=Vout/Vin, Pcond=I²[D*Rhigh+(1-D)*Rlow]. A = Q1 low-side, small FET high-side, B = reverse. 4.5 V data, 25°C, assumed load, not observed:
| Vin→Vout | Duty | I | A conduction W | B conduction W | B−A W |
|---|---:|---:|---:|---:|---:|
| 12→1 | 0.0833 | 10 A | 0.4108 | 0.8192 | +0.4083 |
| 12→1 | 0.0833 | 3 A | 0.0370 | 0.0737 | +0.0368 |
| 19→12 | 0.6316 | 3 A | 0.0611 | 0.0495 | −0.0116 |

Full 14-case sensitivity [MOSFET CSV](D3313-HW-009-mosfet-scenarios.csv). For low duty the low-side conduction interval dominates; larger lower-resistance FET may be efficient there and smaller lower-gate-charge FET as high-side may reduce switching effort. Actual switching transitions, gate driver, dead time, temperature, parallel FETs and current unknown. **Q1=LS is a strengthened candidate only.** A 30 V VDS rating does not prove a 19 V rail; 19 V±10% gives 20.9 V maximum nominal input and 9.1 V arithmetic margin to 30 V before transient/ringing (not design margin qualification). The same part can be used as load/protection switch. A 1R2 resistor remains a candidate gate resistor, not assigned.

## 4. DR125-220: current/power envelope / Áram- és teljesítmény-korlát

Eaton 4315 (September 2017) gives DR125-220-R candidate 22 µH nominal, OCL 22.36 µH ±20%, 3.70 A Irms (40°C rise without core loss), 4.71 A Isat (approximately 30% inductance drop at 20°C), 39.6 mΩ typical DCR (20°C), 22.2 V·µs under specified 100 kHz loss criterion. The vendor's separate April 2018 equivalent model gives L 22 µH, self-resonant frequency 16.6 MHz, C1-parasitic 4.19 pF, R1 31.84 kΩ, winding R2 39.6 mΩ. **Model C1 is not our board capacitor 032.** The suffix/maker and actual part health are not confirmed; ratings and thermal targets do not authorize actual operation.

Conditional screening: ideal triangular ripple ΔI = Vout(1−Vout/Vin)/(L*f); I_rms² = I_avg²+ΔI²/12; I_peak=I_avg+ΔI/2. Define screening ceiling min(sqrt(3.7²−ΔI²/12),4.71−ΔI/2). Uses catalog conditions, not safe continuous current; saturation definition already allows rolloff, core loss ignored; no assurance at temperature.

| Vin→Vout (nominal L 22 µH, assumed f=300 kHz) | Ripple A pp | Screening avg A | Arithmetic Pout W |
|---|---:|---:|---:|
| 19→12 | 0.670 | 3.695 | 44.34 |
| 19→5 | 0.558 | 3.696 | 18.48 |
| 19→3.3 | 0.413 | 3.698 | 12.20 |

44 sensitivity cases, 17.1/19/20.9 V and hypothetical 12 V intermediate, 300/600 kHz, nominal 22 or 17.888 µH (=0.8×22.36 catalogue OCL). See [inductor CSV](D3313-HW-009-inductor-scenarios.csv). 0.542 W nominal DCR loss at 3.7 A RMS, excluding core loss and hot resistance. 19→12 is compatible with comparatively higher transferred power via this coil; 19→5 and 19→3.3 still possible for lower power branches. A filter/boost or different converter architecture remains possible. **Not a measurement, no implied E1 12 V rail.** No allocation of APU 25 W TDP to a single rail. E-family OEM manual does not rate this board for the S-series 12 V external supply, and its feature table distinguishes E from S.

## 5. X01 role alternatives and mechanical correlation / X01 szerep és mechanikai összefüggés

| ID | Explanation | Evidence supporting | Contradiction / missing |
|---|---|---|---|
| X-H1 | Input-side MLCC bypass, e.g. VIN–ground of nearby buck or protection network | historical A/B 0/~19 V if identity correct; local FET/C2/MLCC group; reference shows filled SMD | old A/B mapping unknown; current donor no rating; connected nets unproved |
| X-H2 | Output/local low-voltage decoupling | 2.5 V C1, R45 pair and nearby switching group; reference morphology | old 19 V if definitely across same pads would contradict ordinary low-voltage bypass; no connectivity |
| X-H3 | Bootstrap/snubber/gate/control or other network | near FET stage, unmarked two-terminal body; alternate floating potentials | no original value or function; topology unresolved |
| X-H4 | MLCC flex crack, pad/trace mechanical damage, donor mismatch, or combined failure | location immediately adjacent to mounting hole; earlier cooling/backplate work preceding fault; TDK documents bending/screw fastening as possible ceramic crack mechanism and short/open | no contemporaneous strain/raw measurement or original component microscopy; cannot call causation or actual crack |
| X-H5 | Unrelated upstream fault, reset/PGOOD/VRM/SoC or firmware issue | historical LED/audio/USB reports non-specific | chronology and observed symptoms cannot isolate fault; no modern measured state |

HU: A rögzítőfurat melletti hely + a dokumentált szerelési előzmény + a TDK gyártói mechanikai hibamechanizmus együtt **erős kutatási irány**, de nem bizonyított hibaok. A 0.01–0.02 Ω/OL és 100 Ω/OL történeti állításokat külön tartjuk; nem következtetünk az eredeti alkatrész biztos zárlatára, és nem azonosítunk mérési pontot az archív A/B jelből. A barna, kétvégű forma önmagában nem ad C, V, dielektrikum vagy belső állapot adatot. A beültetett donor jelenleg nem minősíthető megfelelőnek.

EN: The location next to a mounting hole, earlier mechanical history and documented MLCC flex-crack mechanism form a coherent line of inquiry, not confirmed causation. Old 0.01–0.02 Ω/OL vs 100 Ω/OL conflicting reports are preserved, not reinterpreted as a definite short. The candidate donor is unqualified.

## 6. Logic and firmware dependencies / Vezérlési függőségek

Microchip F05 describes SCH5627 3.3 V LPC, AMD SB-TSI, reset and Power OK generation; NS = QFP128. This strengthens 002 supervision as a functional capability without identifying exact E1 pins. GitHub torvalds/linux driver documentation (code F06) describes BIOS motherboard-specific watchdog initialization and a separate embedded monitoring protocol; an available sensor/watchdog capability is not proof of actual power sequencing or wiring. APU2 coreboot F07, current source at fixed commit, explicitly configures SVI2 command behaviour before AGESA and early LPC GPIO configuration. This independently reinforces an interaction between firmware and voltage-controller state on an AMD reference design. It does NOT prove Fujitsu BIOS equivalence or justify applying the code/register write to E1. Distinguish DC power, standby, supervisor/reset, dynamic VDD/VDDNB and POST. Previously reported 5 V USB only establishes a historical local supply observation, not S0. No new firmware programming.

```mermaid
flowchart TD
 D["OEM 19 V DC"] -.-> P["Protection / input grouping unresolved"]
 P -.-> I["010 DR125-220: intermediate/filter candidate"]
 P -.-> A["Auxiliary / direct branches"]
 I -.-> A
 A -.-> S["002 SCH5627-NS: reset/Power OK capability"]
 A -.-> B["3.3 / 5 / DRAM candidates: 005,006–009"]
 S -.-> V["Unknown SVI2 controller / EN / PGOOD"]
 P -.-> V
 I -.-> V
 V -.-> R["003/004 R45 low-voltage stage candidates"]
 R -.-> C["024≈032; 027 other cap candidate"]
 C -.-> CPU["001 GX-424CC"]
 X["033 X01: occupied homologous footprint"] -.-> P
 X -.-> R
 X -.-> V
```

Dotted edges represent hypotheses, not actual nets. Input protection, intermediate converter, output stage and switching/control X01 alternatives must remain separate until copper endpoints proven. Neither layer count nor internal net routing is established.

## 7. Sources and multilingual search log / Források és keresési napló

G01 — Slovak gallery, author-reported D3313-E1/GX-424CC: https://retrohw.wordpress.com/fujitsu-futro-s920/ . Full-resolution board photo https://retrohw.wordpress.com/wp-content/uploads/2024/07/img-20230616-112242757-mfnr.jpg (2904×3288; 2,851,383 bytes; SHA256 e27f57264cb9f02d251ff51043143237bbc80cd2d58aa82bc090fb9885eb64b1). Public URL and hash, no raw photo redistribution. 
G02 — Same gallery macro https://retrohw.wordpress.com/wp-content/uploads/2024/07/img-20230616-112250581-mfnr.jpg (3064×3088; 3,181,063 bytes; SHA256 cf0a946c4bba92f953119a5018bba81ccebc5c25e9a81052b65d6fc8cbc1c850). Same reference specimen, not independent evidence. 
G03 — Related Slovak post https://redhawk75.wordpress.com/2024/04/30/retro-hw-fujitsu-futro-s920/ ; likely overlapping device, no independent count. 
F01 — Infineon BSC0902NSI rev2.4 (2019): https://www.infineon.com/dgdl/Infineon-BSC0902NSI-DataSheet-v02_04-EN.pdf?fileId=db3a30433072cd8f01308ea027703424 and https://www.infineon.com/part/BSC0902NSI .
F02 — Infineon BSZ065N03LS: https://www.infineon.com/assets/row/public/documents/24/49/infineon-bsz065n03ls-datasheet-en.pdf and https://www.infineon.com/part/BSZ065N03LS .
F03 — Eaton Technical Data 4315 (2017), p4: https://static.datasheets.com/doc/18439349-eaton-dr127-330-r-ds.pdf ; Eaton DR125 equivalent model (2018) https://www.eaton.com/content/dam/eaton/products/electronic-components/resources/product-data/eaton-equiv-spicesimple-dr125.pdf#page=1 . 
F04 — Texas Instruments SLPA009A (synchronous buck losses) https://www.ti.com/lit/an/slpa009a/slpa009a.pdf ; SLVA477C (buck current equations) https://www.ti.com/lit/an/slva477c/slva477c.pdf .
F05 — Microchip SCH5627: https://www.microchip.com/en-us/product/sch5627 ; DS00001731A p9 https://ww1.microchip.com/downloads/en/DeviceDoc/00001731A.pdf ; Chinese-hosted same document https://ww1.microchip.com/downloads/cn/DeviceDoc/cn569425.pdf (not independent).
F06 — Linux hwmon docs, fetched https://github.com/torvalds/linux/blob/1e61db4fe7c354e8414e0ea90424301678ab0d41/Documentation/hwmon/sch5627.rst , blob 5f521c6e90ab6955f72e995e8b98bd61dbb226a8.
F07 — coreboot APU2 source, fetched https://github.com/coreboot/coreboot/blob/dff4740eca3971b120d1b73731d247f72593cb69/src/mainboard/pcengines/apu2/romstage.c , blob 9492ede8793279214b1067e3516dc9eb20f3957e.
F08 — TDK flex crack mechanism https://product.tdk.com/en/contact/faq/capacitors-0084.html ; consequences https://product.tdk.com/en/contact/faq/capacitors-0086.html ; land/mechanical stress https://product.tdk.com/en/techlibrary/solutionguide/mlcc_flex-crack-land-pattern.html .
F09 — Fujitsu D3313 2015 official manual mirror https://messtechnik-sachs.de/fileadmin/user_upload/downloads/D3313_Sx/Manual_D3313.pdf ; E/G feature distinction https://manuals.plus/fujitsu/d3313-industrial-mainboard-manual.pdf .
F10 — Related S920 PCIe report https://github.com/Sonic0/notes.andreasalvatori.dev/blob/e7aa54bd58fa0d0c47e5c29ea0662a1fffabb5b8/content/posts/hardware/fujitsu-futro-s920-pcie.en.md blob fd180836d75408aa7ade6d5595baac4651ddf7b9: explicitly A1x BIOS; not E1 firmware. Rejected for E1 firmware/rail transfer, confirms danger of chassis model alone.
F11 — Prior HW-007 own P1/P2 photographic register and map; HW-008 OEM/AMD/reference-study documents.

| Search scope | Outcome |
|---|---|
| EN: D3313-E1 schematic boardview, 19 V power, rear/top/board photos | No exact schematic. Re-examined G01/G02 at native resolution. |
| ZH: 富士通 S930 主板维修 拆机 原理图 GX-424CC | OEM models and forum/shop leads; no verified E1 schematic; Chinese Microchip brief same as F05, Chinese TI mirror voltage converter theory not E1. |
| RU: D3313-E1 плата ремонт схема питание фото | No revision-specific circuit; previously found S4 review remains analogous only. |
| ES: D3313-E1 reparación placa esquema fuente | No exact circuit, generic/English OEM/product results. |
| DE: D3313-E1 Platine Rückseite Schaltplan | E-family OEM, German forum S6 discussion; no verified E1 back-side photo or schematic. |
| SK: G01/G03 galleries | Strongest visual comparator; same model identifier but assembly/BOM may vary. |
| PL: Elektroda S720 repair | S720/F/S source; not same E1; NCT identification contradicted by observed SCH5627-NS. |
| GitHub D3313-E1, D3313, Fujitsu Futro | LinuxHW/TestDays inventory; noisy unrelated substrings; found F10 explicitly A1x. No independent complete E1 boardview. |
| GitHub SCH5627 (torvalds/linux), SVI2 (coreboot/coreboot) | F06/F07 retrieved pinned sources, useful functional relations, no E1 physical nets. |

## 8. Research gates / Kutatási kapuk

1. Preserve X01 photo-coordinate evidence and verify assembly markings without copying serial labels. Inspect available original P3 photo for exact orientation and possible pad damage (no physical work).
2. For 005, compare place relative to white connector and 006; label 2R2 only as reference-supported candidate; do not alter original HW-007 record. Compare 024/032 and 027 independently, verify own values if existing imagery permits.
3. Identify controller 014 plus 013 from existing reference/own photos; exact E1 official BOM/netlist and underside remain missing.
4. Distinguish X01 H1–H5 using documentary evidence; plan any future unpowered investigation separately only with owner consent after safety review.
5. **No powering, soldering, forced signals or firmware flash; no work on functioning FUTRO units, PET-AI-NEXTGEN or BIOS repo.**

**Outcome / Eredmény:** X01 occupied homologous footprint established with strong external visual support; candidate mechanical mechanism and synchronous buck role and numerical envelope documented; zero new validated E1 copper connections, zero measured rail voltages, no repair.
