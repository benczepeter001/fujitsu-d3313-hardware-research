# Restoration and failure-analysis journal — Fujitsu FUTRO S930 D3313-E1

**Research baseline: 19 December 2026.** This is an independent single-specimen investigation, not an official service manual. It reconstructs historical records; a record timestamp is not necessarily the exact event time. No fresh bench experiment was carried out while preparing this baseline. [Evidence register](../EVIDENCE_REGISTER.md) distinguishes evidence levels, and [sources](../SOURCES.md) defines S01–S14. Working computers remain outside the experiment.

## 1. The first failure: mechanical history, 16–18 October 2026

The investigated FUTRO S930 uses a D3313-E1 mainboard with AMD GX-424CC and was previously reported running R1.10.0 BIOS. Startup difficulties began after processor-cooling work. Earlier records describe short-lived operation followed by shutdown and later inability to reach POST. The owner also reported a rapidly pulsing blue LED and faint recurrent sound. Movement of a mounting backplate and mechanical pressure were mentioned.

The question was whether firmware state, an electrical power fault, or mechanical damage prevented startup. Temporal proximity to repasting does not establish causation. No contemporaneous calibrated SoC temperature, board deflection or rail waveform was preserved for this baseline. Therefore neither the compound nor the heatsink can be named a proven cause.

Earlier reports describe attempts with storage removed and different memory configurations; these did not deliver reliable recovery. The sound and LED behavior reportedly persisted even without RAM. We cannot assign it a manufacturer-defined beep code with confidence. Inspecting mounting pressure and excess paste did not identify a failed electrical component.

The lesson is to retain mechanical damage as a hypothesis while avoiding uncontrolled manipulation. The next physical step is passive documentation of the failed board, not more disassembly of its cooling system merely for comparison.

**Evidence:** E01, E08, E12. **Sources:** S01 §§3–4, S12; manufacturer references S02/S04.

## 2. Firmware integrity and failed recovery attempts, 17–23 October

The first controlled question concerned the integrity of the firmware. The E1/E1x board identifier and reported original R1.10.0 version defined the target. E1 and G1 firmware packages are not interchangeable merely because both belong to the same family. The search for a verifiable public R1.10.0 package was unsuccessful in the retrieved historical record. Recovery information for the related S platform was considered as a procedural reference, not authorization to cross-flash.

The former investigation used a CH341A programmer and SOIC8 connection to acquire a Macronix 64 Mbit-class SPI device. Multiple Windows driver/tool combinations were attempted; the published study notes a USB library error. Successful acquisition produced two bit-identical 8,388,608-byte reads. Preservation and hashing preceded modification. E03–E04 contain the historical published hashes; the original binaries were not independently rehashed here.

The E1 R1.16.0 manufacturer comparison ROM was divided into 128 × 64 KiB blocks. 127 blocks matched; only 0x440000–0x44FFFF differed. The prior UEFI structural report recorded eight valid firmware volumes, 84 FFS files and no invalid volume headers or file checksums. Thus extensive code corruption was not apparent in the then-acquired image. That finding cannot establish electrical readability of the flash in the failed board, firmware runtime state or present flash contents.

Recovery was not immediate. A normal bootable DOS update could not be completed because POST was unavailable. Recovery-jumper and E1 ROM trials also sometimes yielded no image or recognized success signal. USB devices and memory configurations were varied. The faint rapid sound was not treated as a successful BIOS recovery sequence. Retrieved accounts assign differing dates to the first successful recovery; this journal does not manufacture an exact timestamp.

The later successful phase used recovery media and the J5–6 recovery configuration and recorded a long–long–short–short sound pattern. POST returned and Debian booted after returning to normal configuration. This established historical bootability, not permanent resolution of all hardware faults.

**Evidence:** E03–E05. **Sources:** S01 §§5–15, S12, S02. No new firmware programming is proposed until the current electrical fault is understood.

## 3. OEM identity recovery: why booting again was not enough

After firmware recovery, the FUTRO S930 was able to boot, but the original factory Ethernet identity was missing. The prior study reports an empty BIOS MAC field and Linux diagnostics showing no permanent address. A temporary runtime address could permit network use but was not equivalent to restoring factory provisioning.

That raised a separate question: did the Realtek RTL8111/RTL8168G-class controller receive its identity from external EEPROM, internal eFuse, or motherboard firmware? The former public investigation describes Realtek DOS diagnostics, unsuccessful or unsupported EEPROM operations, and eFuse inspection. The documented eFuse write count was zero and relevant data appeared blank (FF). The researchers deliberately avoided irreversible eFuse programming; writing a new permanent value would not necessarily reproduce the original mechanism.

The preserved pre-recovery SPI image contained the original manufacturer identity in the differing OEM region, while the generic manufacturer ROM and post-recovery SPI image contained an FF placeholder. Rather than reverting the entire historical 8 MiB image, the prior experiment constructed a candidate based on the recovered firmware and replaced only the justified 64 KiB region. The previous report records verified selective writing and recovery of the original Ethernet identity after cold boot.

This is strong specimen-specific evidence because converging diagnostic results were tested by a narrowly scoped intervention. It does not establish universal behavior across D3313 units or diagnose the later electrical no-start. A separate unresolved 16 GB mSATA detection issue was retained. No raw personalized firmware, MAC, UUID, serial number or other machine-specific identifiers are published here.

**Evidence:** E04–E07, E18. **Source:** S01 §§16–34. The original repository remains the authoritative record of that separate investigation.

## 4. Later electrical instability, 25–29 October and 5 November

A later incident in the D3313-E1 timeline involved shutdown during operation and a heatsink described as extremely hot. Cooling and power disconnection did not restore dependable startup according to the reconstructed history. Touch perception is not a calibrated temperature. A hot heatsink alone can indicate heat transfer and cannot prove SoC overvoltage or permanent chip failure.

A brown SMD component near a mounting hole became a suspect. An assistant summary dated 29 October described warming, an estimated 1210-sized MLCC and a reported startup after removal. We have not re-examined the original macro photograph or physical part, so the component class and causal relationship with a transient start remain unverified. The same summary described one pad-to-USB-shell resistance of 0.01–0.02 ohm; the 19 December synthesis instead recorded 0.1 kΩ (100 ohm) and OL on the other pad. These readings must not be merged as if they were one reproducible experiment. Instrument mode, exact point, lead resistance and ground reference remain unknown; one summary also combined OL resistance indication and continuity beeping, insufficient to identify a failed capacitor.

A particularly useful owner report from 5 November described empty pads A = 0 V and B = 18.77/19.21 V, with no collapse of the observed input rail during the recurrent sound. This supports an input-side hypothesis, not a component identification. We cannot determine whether the part was a bypass capacitor, TVS or another component from that voltage alone, nor can we assume the adapter was fully stable at every load. A previous 10 µF/50 V replacement suggestion lacked adequate identification. Generic donor schematics are examples of possible circuits, not an E1 bill of materials.

Other historical observations include an unloaded adapter measurement of 19.33 V, 5 V at a USB connector, and input resistance of 1.04 kΩ. The latter is not evidence of an obvious hard short in those circumstances but cannot exclude a short on a different rail or a voltage-dependent fault. The planned 4R7 inductor test was deferred due to access. Coil markings do not identify their output rails.

**Decision:** do not energize until the missing component X01 and physical board condition are clarified. Preserve contradictory records, rather than rewriting the timeline. **Evidence:** E08–E12. **Sources:** S12; S02 and S04 as reference material.

## 5. New literature and source investigation, 19 December

The renewed research looked internationally for manufacturer documentation, board photos, a full E1 circuit diagram or boardview, component datasheets and repair cases. It found the D3313-E arrangement and a detailed technical note for the S variant, but not a full authoritative E1 schematic or boardview. A vendor catalogue and an S920 gallery reporting D3313-E1 with the same CPU offer useful reference leads; exact PCB revisions and readable chip markings require verification.

Fujitsu's D3313-S TechNotes p38 describes a 12 V intermediate architecture and downstream 5 V, 3.3 V and core power. The E variant is documented for nominal 19 V input. Thus the S design suggests questions to investigate but not a confirmed E1 wiring map or alternate adapter rating. An independent D3313-S4 review names a Richtek RT8179A, an AMD SVI2 two-output regulator. If the identical part is confirmed on the failed E1, its datasheet supplies a conditional VCC–EN–output–PGOOD diagnostic chain. Nuvoton NCT5571D is another family-level lead only, without an authenticated E1 pinout.

A Polish S720 no-start discussion resembles one of the historical symptoms, yet the owner discarded the system without a verified repair. This is negative evidence of a documented successful repair, not proof of a widespread defect. A D3313-S13 audio-device repair concerns firmware, not E1 electrical repair. References repeating the Russian S4 review do not count as independent E1 confirmation.

The method must now change: earlier troubleshooting often attempted measurements before establishing the electrical role of the point. Unidentified readings can be misleading. A functional map and a planned experiment now require verified component identity, actual net context, safe test points and a defined question before action.

**Evidence:** E13–E17. **Sources:** S02–S11, S13–S14. See [component map](../COMPONENT_MAP.md) and [power map](POWER_RAIL_MAP.md).

## 6. Next experiment: documenting the baseline without powering the board

The D3313-E1 is still not established as reliable, and its electrical fault location is unknown. The first milestone is not another startup attempt; it is a reproducible annotated board map. With the faulty unit disconnected, record accessible board surfaces, connector region, coils, IC markings and location of X01. Do not remove the heatsink solely for initial images. Use neutral research labels P/L/U/X until the actual silkscreen and electrical connection are established.

Every subsequent experiment must specify the question, context, method, reference ground, identified point, expected value or behavior, actual observation, uncertainty and stop conditions. Missing or unknown components are a gate before energizing. If safe access cannot be achieved, postpone the experiment. Success is reproducible isolation of the first failed stage, not booting at any cost.

**Status: proposed, not executed.** **References:** [measurement protocols](MEASUREMENT_PROTOCOLS.md), [photo protocol](PHOTO_PROTOCOL.md), [experiment template](EXPERIMENT_TEMPLATE.md), [evidence register](../EVIDENCE_REGISTER.md).

## 2026-12-20 — HW-007/HW-008: component register and correlation reconstruction

**Context:** Prior firmware recovery and current power failure are separate phases. Original X01, installed donor value and contradictory historical measurements remain unresolved. **Question:** How far can photographic evidence and AMD/Fujitsu references constrain possible E1 circuits? **Method:** [HW-007 register](../research/HW-007/D3313-HW-007-alkatreszjegyzek.md), 61 records; same-model S6 SoC; 25-sheet Gizmo 2 and 16-sheet APU2c reference drawings; BKDG, GitHub code and multilingual search. **Outcome:** SCH5627-NS marking, Q1/Q3 and C1 explicit evidence; [HW-008](../research/HW-008/D3313-HW-008-correlation-research.md) provides 24 candidate relationships, competing topologies, quantitative sensitivity calculations and exclusion constraints. **Limits:** no complete E1 schematic or stack-up; actual inductance, switch frequency, nets and timings unknown. Negative Chinese/Russian/Spanish and GitHub search outcomes recorded. **Decision:** no energization; first resolve documentary markings and X01 identity. **Evidence:** HW-008 R01–R14, E19–E24. Working FUTRO units and PET-AI-NEXTGEN untouched.

## 2026-12-20 — HW-009–011: virtual reconstruction and OEM archive

**Context:** X01 value and role unresolved. **Method:** [HW-009](../research/HW-009/D3313-HW-009-virtual-reconstruction.md) six photo landmarks and held-out target, 44 inductor and 14 MOSFET scenarios; [HW-010](../research/HW-010/D3313-HW-010-constraint-reconstruction.md) ideal buck/capacitor models and published PRISM/other reconstruction methods; [HW-011](../research/HW-011/D3313-HW-011-oem-archive-research.md) official Kontron/Fujitsu records, multilingual and GitHub search. **Outcome:** 7.66 px X01 holdout residual, Kontron S6 PDN dated 2020-08-14, E1x vendor document metadata and independent third-party E1 diagnostic. **Limits:** no E1 netlist, layer image or verified original X01 value; indexed archive link did not yield verified file content. **Decision:** preserve evidence graph and conditional models; focus on archive records. No powering, soldering or working-unit investigation. **Evidence:** E25–E31.

## 2026-12-20 — HW-012 differential diagnosis

[HW-012](../research/HW-012/D3313-HW-012-analytical-diagnosis.md) synthesizes parts register, 24 candidate relationships, photo registration, OEM and overseas repair analogues. 671 conditional model rows, four anchors PASS, 11 role/fault hypotheses. X01 input bypass leads conditionally if historic A/B represents actual VIN/GND; no proof of original short, exact cap value or E1 net. Donor/secondary damage and downstream protection distinguished. Contradictory resistance reports kept separate. No hardware experiment.


## 2026-12-20 · [HW-021](../research/HW-021/D3313-HW-021-BOM.md)

62 records, including 57 image locations or groups and 5 unlocated candidates. Previously missing X01 now holds an unidentified donor. New 062 (IN) right to jack center measured 0.3 Ω, B to center OL (200 Ω). All four R45 measurements were relative to B. Winding continuity, X01 value and root cause remain open. Keep unpowered.



## [2026-12-20 · HW-023](../research/HW-023/D3313-HW-023.md)

HW-023 · Historical A/B maps near X01. A bypass spur differs from a shared feed. Neither pad damage nor a failed device is established.

