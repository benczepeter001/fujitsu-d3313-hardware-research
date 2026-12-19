# Fujitsu D3313-E1 Hardware Research

**Independent board-level failure analysis and repair research — Fujitsu FUTRO S930 (AMD GX-424CC).**  
Status: **research baseline, fault not yet isolated** · 2026-12-19.

[Magyar változat](README.hu.md) · [Research state](RESEARCH_STATE.md) · [Evidence register](EVIDENCE_REGISTER.md) · [Component map](COMPONENT_MAP.md) · [Sources](SOURCES.md)

## Why this project exists

A FUTRO S930 became unreliable after work around its processor and heatsink. Previous investigations restored POST and machine-specific Ethernet identity through controlled firmware recovery; a subsequent electrical failure remains unresolved. This repository continues that work at board level, with explicit boundaries between manufacturer documentation, historical observations, measurements, and hypotheses.

The earlier, separate [BIOS recovery and firmware analysis project](https://github.com/benczepeter001/fujitsu-d3313-bios-recovery) established a reproducible 8 MiB SPI acquisition and selective OEM-region restoration. Its successful firmware outcome is **not** evidence that the present board has working power rails or an intact CPU.

## Research journal

- [English restoration journal](docs/RESEARCH_JOURNAL.en.md) — chronological narrative, previous successes and failures, interpretation, and next experiments.
- [Magyar helyreállítási napló](docs/RESEARCH_JOURNAL.hu.md) — the corresponding Hungarian narrative.
- [Power rail map](docs/POWER_RAIL_MAP.md) — functional map with explicit evidence levels; **not a physical boardview or schematic**.
- [Measurement protocols](docs/MEASUREMENT_PROTOCOLS.md) — staged, non-destructive tests and stop gates.
- [Documentation standard](DOCUMENTATION_STANDARD.md) — how to write each self-contained research entry.
- [Contribution guide](CONTRIBUTING.md) — useful reports, photographs, board revision evidence, and privacy.
- [Initial diagnostic report (Hungarian archive)](archive/2026-12-19_initial_diagnostic_report.hu.md) — superseded where later historical evidence is documented.
- [Change log](CHANGELOG.md) — baseline and subsequent revisions.

## Core findings and limits

The D3313-E1 is a member of the D3313 family. Some S920 units use the same reported board identifier, but complete PCB revision must still be checked. Fujitsu documentation specifies nominal 19 V input for the E variant. The D3313-S reference board has a documented 12 V intermediate power architecture; its presence on E1 is unconfirmed. RT8179A and NCT5571D are leads, not verified IC identifications on this specimen. No complete public E1 schematic or boardview was found in the initial research.

## Safety and contribution

Only the already-faulty board is within scope. Operational computers must not be dismantled, measured, or cannibalized for comparison. No blind voltage injection, jumper bridging, reflow, unexplained component replacement or powering a board with unresolved missing components. The project is not a manufacturer-approved service procedure. Do not upload machine-specific firmware, credentials, MAC addresses, serial numbers, or identifiable photographs. External manufacturer documents are linked, not redistributed.

Independent observations and corrections are welcome through Issues. Please include a board revision and explain how a result was obtained, rather than submitting an unsupported diagnosis. The baseline intentionally records open questions and negative results.

The new repository's license is pending the owner's selection; the prior BIOS project's license is unchanged.
