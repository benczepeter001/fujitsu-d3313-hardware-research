# D3313-HW-010 — Constraint-based PCB reconstruction / Korlátalapú NYÁK-rekonstrukció
Date: 2026-12-20. Documentary analysis only. Status: OPEN. No power-on, measurements or hardware changes.

## HU — Kérdés és módszer
A HW-007 61 rekordja és HW-008 24 jelölt kapcsolata, valamint a HW-009 összeillesztett fotói lehetővé teszik egy feltételes, gráfalapú áramköri modell felépítését. Nem teszik lehetővé a belső rétegek tényleges rekonstruálását. A cél a hipotézisek kizárása és a bizonytalanság megőrzése, nem hiányzó vezetősávok kitalálása.

### Szakirodalom és szoftver
- R10-01: Maliński/Okarma, PRISM, SoftwareX 35 (2026), DOI [10.1016/j.softx.2026.102959](https://doi.org/10.1016/j.softx.2026.102959). A publikáció metaadatai szerint két rétegű panelek párosított képeit dolgozza fel, OCR, pad/via illesztés, netgráf, kézi korrekció, KiCad export. [Forráskód 9189c87](https://github.com/KamMalinski/PRISM/commit/9189c87); README blob 24e35e8aff2712859a2a17a012c7677d2548ccce, beolvasva. Alpha állapot; AGPLv3; nem futtattuk és nem másoltuk a kódját. E1 belső vezetősávot nem igazol.
- R10-02: Ugyanezen szerzők [Vision-Based Reconstruction of Electrical Schematics from Printed Circuit Board Photographs](https://doi.org/10.3390/electronics15143125), Electronics 15(14), 3125 (2026). Közös módszertani család, nem független bizonyíték. Explicit bizonyítékgráf és szerkeszthető kapcsolás.
- R10-03: Kleber, Nölscher, Kargl, [Automated PCB Reverse Engineering](https://www.usenix.org/conference/woot17/workshop-program/presentation/kleber), 2017, automatizált alkatrészfelismerés és dokumentumfeldolgozás; jelentős manuális/technikai korlátok.
- R10-04: [PCB Reverse Engineering Using Nondestructive X-ray Tomography and Advanced Image Processing](https://ieeexplore.ieee.org/document/7820117), IEEE 2017. Röntgen/CT módszertani példa; ilyen E1 képadat nincs.
- R10-05: [PCBRE](https://github.com/pcbre/pcbre), README blob 84f04d28278970d7deea97266cf2152521256d3f beolvasva; félautomata/kézi térképező, régi függőségek, dokumentációs hiány. Nem futtattuk.
- R10-06: PRISM cikkből azonosított [PCB ReTrace](https://github.com/dev-lab/pcb-retrace), [CT/netlist tanulmány](https://doi.org/10.1038/s41598-024-84635-2). További ellenőrzésre jelölt; nem E1 adat.

### Gráf és döntési szabály
Minden csomópont: komponens/hely, pad vagy virtuális domain; minden él: két végpont, forrás, revízió, bizonyítékosztály, ellenhipotézis, dátum. A fotóhely és a rézkapcsolat külön él. A látható összeköttetés csak optikai hipotézis, ha nem követhető a teljes út. Net-összevonás tilos pusztán a közös alkatrész, szín, közelség vagy típusszám alapján. A hipotézisek (közvetlen 19 V-os buck vagy köztes tápsín) alternatív ágak. A MOSFET adatlapja korlát, nem topológiai igazolás; a 2.5 V-os kondenzátor nem lehet névleges 19 V-os tápsínen normál folyamatos üzemben, de a tényleges hálózata ismeretlen. X01 helyazonosság nem elektromos azonosság. Az azonosító téves egyesítését a hálózat zárolásával kell elkerülni.

## Numerical sensitivity / Számítások
Assumptions only: ideal CCM buck, Vin = 19 V, L = 2.2 µH (reference photo candidate, not E1 measured), f = 500 kHz (arbitrary scenario), zero losses.
D=Vout/Vin, ton=D/f, ΔIL=Vout(1-D)/(L f), Ipeak=Iout+ΔIL/2. At 1 A average, scenarios with ΔIL >2 A do not satisfy continuous conduction; do not extend CCM equations to DCM. Values rounded.

| Vout V | D % | ton ns | ΔIL A p-p | minimum ideal CCM load A |
|---:|---:|---:|---:|---:|
| 1 | 5.26 | 105.3 | 0.861 | 0.431 |
| 1.2 | 6.32 | 126.3 | 1.022 | 0.511 |
| 1.5 | 7.89 | 157.9 | 1.256 | 0.628 |
| 3.3 | 17.37 | 347.4 | 2.479 | 1.239 |
| 5 | 26.32 | 526.3 | 3.349 | 1.675 |
| 12 | 63.16 | 1263.2 | 4.019 | 2.010 |

For the same 1.2 V output fed by a hypothetical 12 V intermediate bus: D=10%, ton=200 ns, ΔIL=0.982 A; vs 19 V: 6.32%, 126.3 ns, 1.022 A. A similar ripple cannot discriminate between the two buses. Actual controller minimum pulse time, load, inductance, voltage and losses are unknown.
 
Capacitor scenario: C=560 µF, E=½CV². At 1.2 V E=0.403 mJ; at 2.5 V E=1.75 mJ (rating, not rail). Ideal droop ΔV=ΔI Δt/C: 1 A for 100 µs gives 0.179 V; double capacitance (two 560 µF in parallel, hypothetical only) gives 0.089 V. For ESR=10 mΩ assumed, immediate step=10 mV per capacitor at 1 A or 5 mV for two equal parallel parts. No connection between the two capacitors or X01 is established; these are illustrative.
 
Historical resistance values must NOT be unified: 0.01–0.02 Ω versus 0.1 kΩ (100 Ω) and OL. An ideal 19 V across 100 Ω would imply 0.19 A and 3.61 W; across 0.02 Ω would imply 950 A and 18.05 kW, physically invalid as a sustained real-adapter scenario due to current limiting, impedance, protection. This calculation demonstrates why the two reports imply fundamentally different models, not that any original part was shorted. Meter lead resistance, method, polarity, in-circuit paths and timing unknown. Do not energize to test.

## EN — Interpretation and limitations
The 61 records (not 61 identified parts), 24 candidate relationships and HW-009 photo registration provide a constraint set, not a physical E1 netlist. Assign every edge explicit endpoints, source revision, evidence grade and a competing explanation. Retain the 19 V-direct and intermediate-bus variants as distinct graphs. Component adjacency and shared SoC are insufficient to merge nets. The photo method cannot recover concealed layers; a reference board's stack-up cannot be transferred. X01 is a homologous occupied footprint on a comparator, not an electrical identification. All numerical calculations are ideal conditional models, no measured operating parameters. Prior contradictory resistance figures remain separate. Literature and source code were inspected but neither PRISM nor PCBRE was executed. No firmware or equipment changes.

## Next gate / Következő kapu
Physically safe research only from currently available images. Prepare an evidence graph for the exact revision with visible regions, unknown endpoints and mutually exclusive models. Exact underside photography, primary netlist, original part value and layer geometry are missing. No new measurement or intervention authorized; working FUTRO units, PET-AI-NEXTGEN and BIOS repository untouched.
