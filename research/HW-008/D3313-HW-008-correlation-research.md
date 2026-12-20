# D3313-HW-008 — Alkatrész–tápág korreláció és referencia-kapcsolási rajzok
# Component-to-rail correlation and reference schematics

**Date / Dátum:** 2026-12-20 · **Phase / Fázis:** documentary reconstruction only / kizárólag dokumentációs rekonstrukció.  
**Specimen:** failed Fujitsu FUTRO S930 D3313-E1, AMD GX-424CC. **Not a schematic, not a boardview, not an instruction to energize.**  
**Baseline:** HW-001–007; previous hardware repository commit `ac38372834f7b2063be6ffabcf52c656e7e1c160`. HW-007 has 61 research records, not 61 distinct identified parts.

## 1. Kérdés és fő eredmény / Research question and principal result

HU: A HW-007 hely-, felirat-, érték- és tokadatainak összevetése a Fujitsu D3313-S mérnöki TechNotes v1.4 dokumentumával, az AMD Family 16h 30h–3Fh gyártói BKDG-jével, két önálló kapcsolási rajzzal és nyilvános forráskódokkal. A cél olyan **ellenőrizhető kapcsolati hipotézisháló**, amely azonosítja a lehetséges tápágakat és a szerepükből következő kompatibilitási feltételeket, nem pedig egy kitalált gyári hálózatlista.

EN: Compare the HW-007 location, marking, rating and package register against the Fujitsu D3313-S engineering TechNotes v1.4, AMD Family 16h 30h–3Fh BKDG, two independent schematics and public source code. The goal is a **testable correlation graph** and constraints on possible rail functions, not a fabricated factory netlist.

HU: Az új legerősebb forrás a 25 lapos AMD FT3 Gizmo 2 kapcsolási rajz (Rev D, 2014-12-12) [R03]: ágelosztás, indítási állapotok, leválasztás, memória- és APU-ellátás; a 16 lapos, gyártói PC Engines APU2c rajz [R04] pedig független összehasonlító megvalósítás. Az S6-tal fennálló GX-424CC típusazonosság [R02] erősíti a Fujitsu-funkcionális analógiát. Egyik rajz sem D3313-E1. FT3 Kabini és FT3b Steppe Eagle eltérő processzorváltozatok: a Gizmo 2 GX-210HA, az APU2 GX-412TC, az E1 GX-424CC. A teljes lábkiosztás, vezérlő és indítási idők átvitele tilos.

EN: The 25-sheet AMD FT3 Gizmo 2 schematic (Rev D, 2014-12-12) [R03] adds power distribution, state dependencies, decoupling, memory and APU supply; the manufacturer’s 16-sheet PC Engines APU2c drawing [R04] provides an independent comparative implementation. The S6 uses the same GX-424CC model [R02], strengthening the Fujitsu functional analogy. None of these is the D3313-E1 drawing. GX-210HA, GX-412TC and GX-424CC are different processor variants; do not transplant pin maps, regulator models or timings.

## 2. Bizonyítékhierarchia és rétegek / Evidence hierarchy and PCB layers

| Level | Scope / Hatókör | Result / Eredmény |
|---|---|---|
| OBS | HW-007 photos / fotók | SCH5627-NS, Q1/Q3 markings, C1 rating, eight coil-like locations, donor presence; physical adjacency only. |
| OEM-E | E-family OEM manual [R01] | 19 V nominal, ±10%; connector functions; no trace or internal layer stack for this specimen. |
| OEM-SoC | AMD BKDG [R05] | VDD and VDDNB voltage domains, SVI2 and dynamic transitions; 0.9 V boot VID is a processor-family design datum, not a measured rail. |
| RELATED | D3313-S TechNotes [R02] | 6-layer S-series PCB (p12); p38 major rails through 12 V; S6 GX-424CC; not E1 stack-up. |
| RELATED | Gizmo 2 [R03], APU2c [R04] | Independently drawn rail domains and startup dependencies, distinct regulator choices. |
| SECONDARY | Krysio PoE repo [R08], Linux hardware probes [R10], 15h.org [R11] | Reported connections and enumeration on other units or unspecified revisions. Not E1 copper or safe test points. |

HU: A TechNotes S-változatnál hat réteget ír le, az AMD BKDG 52740 táblázatai 4 és 6 réteges FT3b memóriaterveket is tárgyalnak (pp.88–90) [R05]. Ez nem igazolja az E1 rétegszámát és rétegrendjét. Fotón csak a látható felszíni kapcsolatot lehet feljegyezni; via-k, föld- és tápmezők, esetleges belső útvonalak külön jelölendők. Egy fotókhoz illesztett geometriai csomópont nem elektromos csomópont.

EN: S-series documentation specifies six layers; AMD discusses 4- and 6-layer FT3b memory implementations. Neither establishes the E1 stack-up. Record visible surface traces, vias, potential ground/power planes and inferred internal paths separately. A registered photo coordinate is not an electrical node.

## 3. Topológiai korreláció / Topological correlation

The following three alternative architectures remain open; the arrows are functional hypotheses, not proven E1 connectivity. H1 is consistent with the D3313-S reference; H2 and H3 prevent anchoring bias.

```mermaid
flowchart TD
 D["020 DC input: OEM-E 19V nominal"] -.-> P["Input protection / filter: unknown"]
 P -.-> X["033 X01: possible input-associated branch, OPEN"]
 P -.-> I["H1: 12V intermediate? / 010 candidate"]
 P -.-> A["H2: direct input to converters?"]
 P -.-> B["H3: mixed direct/intermediate branches?"]
 I -.-> S["5V, 3.3V and standby/run groups?"]
 A -.-> S
 B -.-> S
 S -.-> E["002 SCH5627-NS supervision, enable/reset logic?"]
 S -.-> M["DRAM/auxiliary rails?"]
 S -.-> SPI["057 SPI flash supply?"]
 E -.-> VR["VRM controller unknown; 060 RT8179A related only"]
 I -.-> VR
 A -.-> VR
 VR -.-> C["003/004/006/007: VDD/VDDNB/memory candidates"]
 C -.-> SOC["001 GX-424CC"]
 S -.-> PER["058 LAN, 059 audio, USB/SATA"]
 SPI -.-> SOC
```

| Edge candidate | Supporting evidence / Alap | Alternatives and falsifier / Alternatíva és cáfolat |
|---|---|---|
| 020 → input protection | E manual gives DC input; prior input reports | Specific devices and series path unknown; need copper connectivity and marks. |
| 033 ↔ input/ground (H-X1) | Historical 0 V vs ~19 V only if same pads and orientation; photo near power parts | Raw measurements discrepant; cannot map old A/B; gate/boot or other topology H-X2/X3 remains open. |
| 010 ↔ 19-to-12 converter (H1) | 22 µH candidate, S p38 intermediate, location near 013 | Could be other supply, filter or lower-frequency conversion. Need exact controller, inductor ends and output-capacitor net. |
| 008/009 ↔ 5/3.3 V | equal 3R3 marking, S and both references have auxiliary rails | Equal code does not establish common or different rails; memory/other rail also possible. |
| 003/004 ↔ VDD or VDDNB | equal R45 codes and SoC proximity; AMD two dynamic domains | Could be separate rails or phases of a common output; no common output confirmed. |
| 006/007 ↔ VDD/VDDNB/DRAM/other | equal R47 code, distinct photo locations | Near SIO is not proof of SIO supply; alternative memory/auxiliary converters. |
| 029/030/031 ↔ synchronous switching stage | N-channel power MOSFET part IDs; Q2 weaker | Could be separate phases, parallel devices, load switch or input protection. Exact gate/drain/source pad connections not verified. |
| 032 ↔ low-voltage output filtering | 560 µF, 2.5 V rating | Core, NB, memory or another low rail compatible; incompatible with direct 5/12/19 V normal DC across its terminals. Cannot infer a shared net with X01. |
| 034–041,047–048,051–056 ↔ decoupling/control | MLCC-like packages and local clusters | Could be filtering, signal coupling, timing or compensation; unknown values. |
| 043/045 ↔ gate damping (possible only) | two 1R2 marks; low-ohmic series resistors compatible with damping | Current sense, snubber, other application possible; no net or power rating. |
| 002 ↔ power state supervision | confirmed mark + Microchip family brief, Linux driver [R07] | Logical channels do not identify external circuits, NS pinout or power-request routing. |
| 057 ↔ platform SPI | historical part family, Gizmo architecture | Current physical flash location not confirmed; no programming or clip test. |
| 058 ↔ PCIe LAN; 059 ↔ HD Audio | prior documented LAN family and OEM codec [R01] | exact physical positions still unassigned. |
| 060 ↔ VDD/VDDNB | RT8179A spec [R06] and S4 reference | Richtek device is 1+1 phase architecture, not proof of two VDD phases or E1 installation; controller mark needed. |
| 061 ↔ observed SIO | historical related revision | **Rejected as identification of observed 002**; distinct device elsewhere not ruled out. |

## 4. Számítható mérnöki korlátok / Quantitative engineering constraints

HU: Ideális, folytonos áramvezetésű buck modell: D=Vout/Vin, ΔIL=Vout(1−Vout/Vin)/(L·f). A 300 és 600 kHz értékek **önkényes érzékenységi pontok**, nem az E1 kapcsolási frekvenciái. A számított csúcs-csúcs áramhullámosság nem terhelőáram, és a tekercsek telítési áramának, DCR-jének és a vezérlő típusának ismerete nélkül nem választ ki alkatrészt. Az eltérő topológiáknál a képlet nem alkalmazható közvetlenül.

EN: Ideal CCM buck model. The two assumed frequencies are sensitivity cases, not E1 switching frequencies. Computed peak-to-peak ripple is not load current; without saturation rating, DCR and actual controller it cannot uniquely assign a component. The model does not apply directly to other converter topologies.

| HW-007 record candidates | Vin (V) | Vout (V) | L (µH) | Duty (%) | ΔIL @300 kHz (A pp) | ΔIL @600 kHz (A pp) |
|---|---:|---:|---:|---:|---:|---:|
| 010 | 19 | 12 | 22 | 63.2 | 0.67 | 0.33 |
| 008/009 | 19 | 5 | 3.3 | 26.3 | 3.72 | 1.86 |
| 008/009 | 19 | 3.3 | 3.3 | 17.4 | 2.75 | 1.38 |
| 008/009 | 12 | 5 | 3.3 | 41.7 | 2.95 | 1.47 |
| 008/009 | 12 | 3.3 | 3.3 | 27.5 | 2.42 | 1.21 |
| 003/004 | 12 | 1 | 0.45 | 8.3 | 6.79 | 3.40 |
| 006/007 | 12 | 1 | 0.47 | 8.3 | 6.50 | 3.25 |
| 006/007 | 5 | 1.5 | 0.47 | 30.0 | 7.45 | 3.72 |
| 008/009 | 5 | 1.5 | 3.3 | 30.0 | 1.06 | 0.53 |
| 010 | 12 | 5 | 22 | 41.7 | 0.44 | 0.22 |
| 010 | 19 | 5 | 22 | 26.3 | 0.56 | 0.28 |

HU: A 22 µH jelölt egy nagyságrenddel eltér a 0,45/0,47 µH jelöltektől; a 19→12 V példa alacsonyabb hullámosságot ad, de a 12→5 és 19→5 alternatívák is összeillik ezzel az egyszerű modellel. A 3,3 µH pár kompatibilis több periféria- és memóriaággal. Két kisméretű magtáptekercs mellett külön VDDNB és DRAM-váltó is lehetséges. Nincs elegendő adat egyetlen optimum meghatározására. A 25 W TDP nem egyetlen 1 V-os sín villamos terhelési specifikációja.

EN: The 22 µH candidate is an order of magnitude apart from sub-µH candidates; several converter scenarios fit it, not just 19→12 V. The 3.3 µH pair is compatible with memory or peripheral rails. Multiple low-inductance coils could service separate voltage domains, or shared phases. The SoC 25 W TDP must not be allocated as a single electrical rail load.

### 4.1 Geometry, not continuity / Geometria, nem folytonosság
Using identical page 1 pixel coordinates only: 003–004 distance ≈118 px; 006–007 ≈178 px; 008–009 ≈165 px. These are geometric comparisons under the same image, not millimetres, not electrical dependencies. In page 2, X01 (033) lies nearer Q2 (030) than Q1 or Q3 by Euclidean photo distance; that is merely a priority for visual correlation. Do not equate distances across image pages, and resolve the possible 024/032 duplicate with registration before counting.

## 5. Reference power dependency matrix / Referencia tápfüggőségi mátrix

HU: Gizmo 2, 4–5. lap és 22–25. lap [R03] elkülöníti az állandó tápokat, a készenléti memóriaellátást, üzemi ágakat és az APU dinamikus tápjait; ezt az **állapotok szerinti szétválasztást** vesszük át, nem a referencia feszültségeit. PC Engines APU2c 14–16. lap [R04] függetlenül dokumentál bemeneti, 3.3/5 V, 1.8/0.95 V, VMEM/VTT és VCORE/VNB áramköröket. A S6 gyári blokkvázlat [R02] kevésbé részletes, de közelebbi Fujitsu-rokon. Az egykori 5 V USB nem bizonyít teljes S0 üzemet és nem zárja ki hibás enable/PGOOD/reset láncot.

EN: Gizmo's sheets 4–5 and 22–25 distinguish always-on, memory standby, run and dynamic SoC domains. Transfer the distinction, not the numerical rail specification. APU2c sheets 14–16 independently document input, auxiliary, memory and core/NB domains. S6 is the closer Fujitsu sibling but its diagram is less granular. Historical 5 V USB does not establish S0 operation or exclude an enable, power-good or reset issue.

| Layer of reasoning / Logikai csoport | Relevant candidate IDs | E1 state |
|---|---|---|
| DC and protected intermediate | 020, 033, 010, 013, 029–031 | OPEN; 19 V nominal OEM-E only |
| RTC/standby supervisor | 019, 002, 021, 049 | Candidate; actual sequencing unknown |
| Peripheral / always-on and run supply | 008/009, 022–028, 051–056, 057–059 | historical USB 5 V, no verified distribution |
| DRAM supply and termination | 003–009, 023–028, unidentified controllers | OPEN; no rail assignments |
| VDD/VDDNB switch and feedback | 003/004/006/007, 014, 029–032, 043/045, 060 | strong functional hypothesis, no physical topology |
| Reset / SPI boot | 002, 001, 057, 021 | platform-level hypothesis only |

## 6. X01 prioritization / X01 elsőbbség

- H-X1: input-voltage decoupling or associated network; historical near-19 V and 0 V reports compatible only if the physical pads and ground reference are established. A component across 19 V must be rated for its actual worst-case conditions, not selected merely by size.
- H-X2: bootstrap, gate, snubber or local control path around a switching stage; photo proximity and MOSFETs do not rule this out. A terminal near the input can still be a switching or control node.
- H-X3: different original component category, removed or damaged pad or interrupted trace; colour and package alone do not prove MLCC. Donor value and condition unknown.
- The 2.5 V C1 rating is a useful **exclusion constraint**, not proof of X01 voltage. If the historic X01 19 V association is eventually validated, C1 is not across that same DC voltage.
- The 0.01–0.02 Ω/OL and 100 Ω/OL historical records are incompatible as simple equivalent measurements. Do not collapse them or treat the original part as definitively shorted. Original raw instrument conditions missing.
- **STOP: no power, no replacement, no bridging, no voltage injection, no forced EN, no firmware reflash, no measurements on working boards.** Next investigation remains documentary: zoom/rotate existing photos, exact part markings, compare revision-specific public photos, locate visible via endpoints, and seek an exact E1 diagram or design files. Any later bench action requires separate owner agreement and safety gate.

## 7. GitHub and multilingual search log / Többnyelvű keresési jegyzőkönyv

| Query / Language | Finding / Result |
|---|---|
| GitHub repos: FUTRO D3313 | Two owner research repositories; no independent E1 schematic returned. Older BIOS repository unchanged. |
| GitHub code: D3313-E1 | LinuxHW/TestDays links to multiple E1 probes [R10], confirming model-level platform records; probe detail could not be opened in this run. No copper map. |
| GitHub code: SCH5627 | Most generic config matches; targeted source of torvalds/linux read; channels VCC, VTT, VBAT, VTR, V_IN [R07]. Channel scaling and labels are software semantics, not an E1 ADC wiring map. |
| GitHub: coreboot/coreboot gizmo2 | Release records and 4.18 Kconfig [R09] establish family 16h KB implementation; attempted romstage.c path returned 404, no invented source contents. |
| GitHub: Krysio/Fujitsu-Futro-PoE | README fetched; 19V, low-voltage and PCIe-related signals reported on an unspecified FUTRO revision. Source explicitly has not validated PoE power supply function. No injection or exact E1 endpoint assignment. |
| GitHub: RT8179A, OZ8321 | Returned irrelevant substring matches; no usable controller-specific boardview. |
| EN: AMD FT3 reference/PC Engines APU2 schematics | New R03, R04, R05; useful comparison across independently designed boards. |
| ZH: 富士通 FUTRO S920 S930 D3313-E1 主板 维修 电源 图纸; Gizmo2 AMD FT3 原理图 电源 时序 OZ8321 | No revision-matched Chinese E1 schematic; retrieved English/Polish material and Gizmo reference; Chinese Gizmo overview [R12] corroborates platform only. |
| RU: Fujitsu Futro S930 D3313 E1 ремонт материнской платы схема питание; D3313 S4 GECID RT8179A обзор дроссели | S4 and semiconductor comparison leads; OEM S930 data; no revision-matched Russian E1 circuit. |
| ES: Fujitsu Futro S920 S930 D3313 E1 reparación placa base esquema fuente no arranca; AMD Gizmo 2 esquema circuito alimentación FT3 secuencia | S920 review with external PoE repository lead [R08], reference schematic, 15h.org candidate board; no E1 boardview. |
| PL: Elektroda S720 no-start [R13] | Related D3313-F/S discussion; broad claim S720/S920 same board cannot override variant-specific manual or observed SIO. |
| DE: Fujitsu manual, D3313-S TechNotes | OEM connector map; six-layer S-series, block level power architecture; E1-specific internal wiring missing. |

## 8. Sources / Ellenőrizhető forrásjegyzék (links, no third-party document redistribution)

- R01 — Fujitsu D3313 short description (2015; E1 product listed): https://support.ts.fujitsu.com/Search/SWP1136296.asp ; PDF mirror https://messtechnik-sachs.de/fileadmin/user_upload/downloads/D3313_Sx/Manual_D3313.pdf ; S930 product datasheet p3 https://gzhls.at/blob/ldb/9/5/3/f/e740e8495c667283d9fe35ca80e986d5bdbf.pdf#page=3 .
- R02 — Fujitsu D3313-S TechNotes v1.4, 97 pp., pp8–12, 38–39, 63, 74; https://notes.andreasalvatori.dev/media/documents/v14-mini-itx-d3313-s4-s5-s6-12-2015.pdf ; p38 mirror https://usermanual.wiki/Collections/Manuals-ES/Fujitsu/D3313S/Documentation/TechNotes/TechNotes_V1.4_Mini-ITX_D3313-S.pdf#page=38 . S-series only, including S6 GX-424CC. Official document via mirror; full binary not locally retrieved.
- R03 — GizmoSphere AMD FT3 Gizmo 2 schematics Rev D, 25 sheets, 2014-12-12. https://manuals.plus/m/c31db8918105ecaa68192b845cda64196fd02a634c9f6ab79c8f23a0c3647221 ; original link reported by element14 https://community.element14.com/products/devtools/single-board-computers/gizmo2/b/blog/posts/gizmo2-adding-external-pwr-and-rst-buttons . Sheets 3–6, 11, 12, 21–25 key. GX-210HA different SoC variant; text extraction reviewed, not a validated E1 simulation.
- R04 — PC Engines APU2c rev 2C, original manufacturer schematic https://www.pcengines.ch/schema/apu2c.pdf ; product https://www.pcengines.ch/apu2c0.htm . Relevant p2,4,14–16; independent GX-412TC board, not E1; page text/visual extraction may contain transcription artefacts, verify schematic visually before exact component use.
- R05 — AMD BKDG #52740 Rev3.06, 2016-03-18, §2.5, pp54–59; FT3b memory layer examples pp88–90. https://www.amd.com/content/dam/amd/en/documents/archived-tech-docs/programmer-references/52740_16h_Models_30h-3Fh_BKDG.pdf ; family applicability supported by reported D3313-E1 GX-424CC CPUID 16.30 https://valid.x86.fr/ev1smj . Full electrical data sheet/power pin map not obtained.
- R06 — Richtek RT8179A manufacturer product specs https://www.richtek.com/en/product-specifications/rt81/rt8179a ; S4 review https://ru.gecid.com/mmedia/fujitsu_evaluation_kit_d3313-s4/ (related, prior HW-007 source).
- R07 — Linux SCH5627 source https://github.com/torvalds/linux/blob/master/drivers/hwmon/sch5627.c (read blob `bcafa4ac543ced5336a01764204aef16ba772ff9`); https://github.com/torvalds/linux/blob/master/drivers/hwmon/sch56xx-common.c ; docs https://www.kernel.org/doc/html/v6.5/hwmon/sch5627.html . OEM related board warns some historical OS probes/reboots, no experiments authorized.
- R08 — Krysio/Fujitsu-Futro-PoE (MIT) https://github.com/Krysio/Fujitsu-Futro-PoE/blob/master/README.md (blob `45f3f6c324d158dfea151a007668823178b6e446`); cross-mentioned in https://www.tonimercer.com/en/reviews/fujitsu-futro-s920 . Community source only.
- R09 — coreboot Gizmo2 historical config https://github.com/coreboot/coreboot/blob/4.18/src/mainboard/gizmosphere/gizmo2/Kconfig (blob `9a0cd3c8c4c371f4f80185561ad49c56bfd65bda`); current release documentation https://github.com/coreboot/coreboot/blob/dff4740eca3971b120d1b73731d247f72593cb69/Documentation/releases/boards_supported_on_branches.md .
- R10 — LinuxHW E1 probe index https://github.com/linuxhw/TestDays/blob/85f48321efe6abe83a1532e89ee10ad928d97d34/Dist/Debian/README.md . Software-reported hardware inventory only; avoid recording other owners' individual identifiers.
- R11 — https://15h.org/index.php?title=Fujitsu_D3313&oldid=3511 ; broad family NCT claim conflicts with our 002 and is not revision-specific.
- R12 — Chinese Gizmo2 review https://www.eepw.com.cn/article/201609/304033.htm .
- R13 — Polish related S720 case https://www.elektroda.pl/rtvforum/topic3895701.html .
- R14 — HW-007 source register (P1–P4, D1–D17) in adjacent HW-007 directory.

## 9. Next research gates / Következő kutatási kapuk

1. **Documentation-only:** acquire and annotate reference schematic pages; recover exact GX-424CC/FT3b electrical reference and an E1 underside photo from authorized existing material, not working hardware. Find manufacturer revision drawings and part datasheets.
2. **Constraint graph:** separate component identity confidence from edge confidence; track photo page, node endpoint, evidence ID, contradicting alternative, verification state; do not call provisional edges nets.
3. **X01:** resolve footprint, original identity and unknown donor; reconcile 024 vs 032. No inference may release safety hold alone.
4. **Future gated step:** only after explicit approval and complete risk review, develop a separate non-invasive unpowered continuity plan for faulty board; no new tests ordered or performed here.
5. The PET-AI-NEXTGEN infrastructure and working FUTRO units remain untouched.

**Outcome:** documentary progress, HW-008 correlation model version 0.1. No E1 schematic, exact layer stack, firmware change, confirmed power rail or successful repair claimed.
