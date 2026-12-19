# Functional power map / Funkcionális tápellátási térkép

Specimen: FUTRO S930, D3313-E1, GX-424CC. Current fault not isolated. This conceptual illustration supports diagnostic planning; it does not establish a netlist, exact startup sequence, or measurable physical pads.

```mermaid
flowchart TD
 A["19 V DC input (E variant: official)"] -.-> B["Input protection? (unknown assembly)"]
 B -.-> C["12 V intermediate? (S variant reference)"]
 C -.-> D["5 V system/USB?"]
 C -.-> E["3.3 V system/SPI?"]
 C -.-> F["CPU VRM? RT8179A candidate"]
 F -.-> G["VDD / VDDNB"]
 C -.-> H["Memory / other rails?"]
 D -.-> I["Power-state and enable logic?"]
 E -.-> I
 I -.-> F
 I -.-> J["Reset / SPI / POST"]
 G -.-> J
```

All dashed arrows are hypotheses about E1. The manufacturer's D3313-S TechNotes (S04, p38) describes a 12 V intermediate architecture and downstream regulators; it does not permit 12 V external supply to an E1. The E-specific nominal input is documented in S02. At a historical instant the USB had 5 V (E09); later an empty pad had roughly 19 V (E11). Neither finding establishes all other rails or current hardware status.

## Measurement decision tree / Diagnosztikai elágazások

- 19 V collapses at source under a safe independent load: investigate adapter separately. If only on board, isolate load/protection rather than guess.
- Input present but an electrically proven protected input lacks voltage: identify protective path and controls; never bridge it.
- Confirmed standby rail absent: regulator, enable and load are hypotheses.
- Standby present, power request absent: switch/control/reset investigation.
- VRM VCC valid but EN inactive: inspect upstream control; do not force EN.
- EN active but output absent: inspect verified power stage, source and load; OCP/OVP may be operating.
- Rails rise and collapse: establish time order with appropriate instruments; DMM cannot exclude brief shifts.
- Stable established rails but no POST: investigate clock/reset, SPI activity, memory and SoC.

Magyarul: a tápágak sorrendjét csak mérés után tekintjük igazoltnak. A 4R7 jelölés nem azonosít feszültséget; egy processzorág kis ellenállása önmagában nem bizonyít zárlatot. A hiányzó X01 alkatrész szerepe mindaddig nyitott, amíg fotó és hálózat-azonosítás nem támasztja alá.
