# Component and node register / Alkatrész- és csomóponttérkép


## [2026-12-20 · HW-023](research/HW-023/D3313-HW-023.md)

HW-023 · A régi A/B hely az X01 környezetébe esik. Az oldalág és a közös tápút hibája eltérő. A padkárosodás és a hibás alkatrész nem igazolt.

HW-023 · Historical A/B maps near X01. A bypass spur differs from a shared feed. Neither pad damage nor a failed device is established.



## 2026-12-20 · [HW-021](research/HW-021/D3313-HW-021-BOM.md)

62 rekord, ebből 57 képi hely vagy csoport és 5 nem lokalizált jelölt. A korábbi hiányzó X01 helyén most ismeretlen donor van. Az új 062 (IN) jobb vége és a középtű között 0,3 Ω, B és a középtű között OL (200 Ω). A négy R45 mérés B felől történt. A tekercsek folytonossága, X01 értéke és a hiba oka nyitott. A lap maradjon áramtalanítva.

62 records, including 57 image locations or groups and 5 unlocated candidates. Previously missing X01 now holds an unidentified donor. New 062 (IN) right to jack center measured 0.3 Ω, B to center OL (200 Ω). All four R45 measurements were relative to B. Winding continuity, X01 value and root cause remain open. Keep unpowered.


**Not a boardview.** Identifiers are research labels, not Fujitsu silkscreen designators. No physical pad is deemed verified until an annotated photograph and electrical connection check establish it on the faulty D3313-E1. See E-register.

| Research ID | Function / funkció | Identification | Confidence / bizonyosság | Next evidence |
|---|---|---|---|---|
| P01 | DC jack | external 19 V nominal | OFFICIAL E02 | identify polarity and GND unpowered |
| P02 | reference GND | net not yet mapped | OPEN | verify DC negative continuity, compensate leads; do not assume all shields ground |
| X01 | missing component near mounting hole | historical A=0/B≈19 V, part type unknown | REPORTED E10/11 | photo, dimensions, markings, U/I topology and trace; no guessed part |
| Q_IN | input MOSFET(s)/protection | exact topology unknown | OPEN | photo & manufacturer markings |
| L01… | inductors | 4R7 mentioned | RECOLLECTION E12 | map coil endpoints & nearby converter, not by marking alone |
| R12 | intermediate supply | 12 V on S design | RELATED E13 | trace and verify E1, do not externally apply 12 V |
| R5 | USB/system | nominal 5 V USB | E09 plus interface function | external USB tester later, only after M1 |
| R33 | system/SPI candidate | 3.3 V family | RELATED | verify actual branch and active state |
| U_VRM | processor regulator | Richtek RT8179A candidate, GQW | RELATED E14 | chip top marking, exact suffix, board routing |
| U_SIO | supervisory/Super I/O | Nuvoton NCT5571D candidate | RELATED E15 | top marking, reliable datasheet |
| U_SPI | firmware | MX25L6473F-class | DOCUMENTED-PRIOR E03 | verify top marking and orientation |
| R_MEM | memory rails | DDR3/DDR3L class | platform/OPEN | identify actual regulator and installed module |
| U_LAN | Ethernet | RTL8111/RTL8168G family | DOCUMENTED-PRIOR E06 | not priority before current rail diagnosis |

## Richtek conditional reference

RT8179A (not automatically B/C): 40-pin WQFN, VCC 22 (5 V), PVCC 37, EN 29 (high ≥2 V/low ≤0.8 V per datasheet), PGOOD 31 and PGOODA 30 open drain, VSEN 5 and VSENA 26, VDDIO 12, PWROK 13, OCP_L 21. Datasheet reference S06. The logic rails and outputs depend on the actual circuit; do not drive EN externally or probe tiny adjacent pins with an ordinary handheld probe. Identify safe electrically equivalent locations first.

## SPI conditional reference

MX25L6473F manufacturer reference (S07): 2.65–3.6 V operating supply, pins 1 CS#, 2 SO/SIO1, 3 SIO2, 4 GND, 5 SI/SIO0, 6 SCLK, 7 SIO3, 8 VCC. Validate chip suffix, package and pin-one mark before relying on pinout. Use a confirmed decoupling capacitor if accessible; do not attach powered programmer and external adapter simultaneously.

## Magyar értelmezés

Egy alkatrész megnevezése nem elég: a konkrét nyákon igazolni kell a feliratot, a bekötést és a mérési pontot. A jelölések addig csak kutatási azonosítók. Az X01 hiányzó alkatrész a legfontosabb nyitott fizikai kérdés, mert a novemberi értékek bemeneti tápágra utalnak, de az alkatrész funkciója és értéke továbbra sem ismert.
