# Sources and provenance / Források és származás

Consultation baseline: 2026-12-19. The sources differ in authority and platform applicability. The links are references, not redistribution of third-party copyrighted photographs, firmware or datasheets.

| ID | Reference | Evidentiary use and limitation |
|---|---|---|
| S01 | [Prior BIOS project](https://github.com/benczepeter001/fujitsu-d3313-bios-recovery), [English README](https://github.com/benczepeter001/fujitsu-d3313-bios-recovery/blob/main/README.md), [Hungarian README](https://github.com/benczepeter001/fujitsu-d3313-bios-recovery/blob/main/README.hu.md), [Sources](https://github.com/benczepeter001/fujitsu-d3313-bios-recovery/blob/main/SOURCES.md) | original project report; historical evidence, not a contemporary repeat; blob hashes in evidence register |
| S02 | Fujitsu [Mainboard D3313 short description](https://support.ts.fujitsu.com/Search/SWP1136296.asp), 07/2015 edition 2 A26361-D3313-Z321-1-7419; [manual mirror](https://messtechnik-sachs.de/fileadmin/user_upload/downloads/D3313_Sx/Manual_D3313.pdf#page=9); [E-series board layout](https://manuals.plus/fujitsu/d3313-industrial-mainboard-manual.pdf#page=2) | primary manufacturer document, exact D3313 E/G supply specification and A/E/G arrangement; no full netlist |
| S03 | [S930 parts catalogue](https://recambiosfujitsu.com/en/components-446/futro-s930.html), [S920 catalogue](https://recambiosfujitsu.com/en/components-445/futro-s920.html) | secondary vendor listings, S26361-D3313-E100 |
| S04 | Fujitsu [TechNotes D3313-S v1.4](https://notes.andreasalvatori.dev/media/documents/v14-mini-itx-d3313-s4-s5-s6-12-2015.pdf), pp. 9, 38–39, 63, 67, 86 | manufacturer document mirrored by third party, S variant only; power architecture, thermal sensor layout, recovery |
| S05 | [GECID D3313-S4 review](https://ru.gecid.com/mmedia/fujitsu_evaluation_kit_d3313-s4/) | independent review identifies RT8179A on S4; not E1 |
| S06 | Richtek [RT8179A DS8179A-08](https://www.richtek.com/assets/product_file/RT8179A/DS8179A-08.pdf), pp. 3–4, 19, 25–27 | primary IC datasheet; conditional on verified part identity |
| S07 | Macronix [MX25L6473F datasheet v1.3](https://www.macronix.com/Lists/Datasheet/Attachments/8667/MX25L6473F%2C%203V%2C%2064Mb%2C%20v1.3.pdf), p.6; [family comparison](https://www.macronix.com/Lists/ApplicationNote/Attachments/2152/AN0864V6-The%20Comparison%20of%20Macronix%20MX25L64xx6_F_E.pdf) | manufacturer pinout / voltage |
| S08 | AMD [Family 16h Models 30h–3Fh BKDG](https://www.amd.com/content/dam/amd/en/documents/archived-tech-docs/programmer-references/52740_16h_Models_30h-3Fh_BKDG.pdf#page=54) | processor voltage-control architecture, not E1 board implementation |
| S09 | [15h.org D3313](https://15h.org/index.php/D3313) | community SIO identification; exact E1 confirmation missing |
| S10 | [Elektroda S720 no-start discussion, 2022](https://www.elektroda.pl/rtvforum/topic3895701.html) | similar symptom; owner discarded unit, no validated component repair; advice not necessarily correct |
| S11 | [Retro hardware from my kitchen: S920/E1](https://retrohw.wordpress.com/fujitsu-futro-s920/), [ParkyTowers D3313-B](https://www.parkytowers.me.uk/thin/Futro/s720/board.shtml) | photo references, E1 author identification vs B variant; quality/PCB revision not independently validated |
| S12 | Internal historical conversation records Oct–Nov 2026 and documentary synthesis 2026-12-19 | sanitized summary only; raw chats, photos, private logs withheld; conflicting reports retained |
| S13 | [D3313-S13 BIOS recovery case](https://www.eventprof.co.uk/repair-guides/gld-112-gld-80-white-screen-of-death-repair-guide/) | related board, firmware procedure only; not validated S930 power repair |
| S14 | Fujitsu [FUTRO operating manual](https://support.ts.fujitsu.com/Search/SWP1206702.asp), [mirror electrical data](https://www.tonimercer.com/assets/pdf/fujitsu-futro-s920/thin-clients-fujitsu-futro-s920-operating-manual.PDF#page=67) | device-level rated adapter voltage/current; use actual model label for testing |

Prior searches included English, German, Polish, Russian and Chinese terms, with a Slovak reference gallery found. No authoritative E1 boardview or complete circuit diagram was identified. The Polish discussion quotes or refers to related S-series review material, so it is not an independent E1 RT8179A confirmation.

## Magyar forráskritika

A gyártói E-változat dokumentációja elsőbbséget élvez. Egy S4/S6 dokumentum nem igazolja az E1 áramköri topológiáját. A fórumbejegyzés nem bizonyít típushibát. Az eredeti személyes méréseket külön jelöltük a korábbi asszisztensi összefoglalóktól. A régi BIOS-projekt változatlan, és a régi eredmények linkelve vannak, nem univerzális javítási utasításként átvéve.

## HW-009–011 source extension (2026-12-20)

- [HW-009](research/HW-009/D3313-HW-009-virtual-reconstruction.md) G01–03 and F01–11: full-resolution reference-photo URLs and hashes, Infineon/Eaton/TI/Microchip/TDK datasheets and pinned software references. Comparator is not independent identical circuitry.
- [HW-010](research/HW-010/D3313-HW-010-constraint-reconstruction.md) R10-01–06: [PRISM paper](https://doi.org/10.1016/j.softx.2026.102959), [pinned code](https://github.com/KamMalinski/PRISM/commit/9189c87), [vision pipeline](https://doi.org/10.3390/electronics15143125), [USENIX](https://www.usenix.org/conference/woot17/workshop-program/presentation/kleber), [IEEE X-ray](https://ieeexplore.ieee.org/document/7820117), [PCBRE](https://github.com/pcbre/pcbre). Methods, not E1 net evidence.
- [HW-011](research/HW-011/D3313-HW-011-oem-archive-research.md) K01–14: OEM Kontron acquisition and S-series PDN, Kontron archived documentation pointer, E1x Fujitsu support indexes, S930 datasheet, Spanish E100 catalogue, independent S930 system diagnostic and comparison sources. Individual URLs, evidence grades, limitations and negative language searches in report.

HU: A gyártói/forgalmazói tükrök nem független második források. A külső fotók, egyedi azonosítók és nyers firmware nem kerültek publikálásra.

## HW-012 — Analog circuits, repair forums and fault models

[HW-012](research/HW-012/D3313-HW-012-analytical-diagnosis.md) S01–S19: Scribd TechNotes S v1.4 (same document as previous mirror), Richtek RT8179A, RTL8111G/GS datasheet, ADI DN78, specific Chinese Xiubxiub and Russian VLab cases, general Badcaps/LeakyMOSFET and Spanish forum, TI buck input/boot/snubber/retry and Murata/TDK capacitor mechanisms. Links, evidence grade and negative Elektrotanya/Badcaps search outcomes in report. No private drawings or original firmware published.
