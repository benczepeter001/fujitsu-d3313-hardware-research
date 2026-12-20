# D3313-HW-007 — Fujitsu FUTRO S930 D3313-E1
## Alkatrészszintű kutatási jegyzék / Component-level research register

**Dátum / Date:** 2026-12-20  
**Állapot / Status:** dokumentációs mérföldkő, részleges fizikai azonosítás / documentation milestone, partial physical identification  
**Hatókör / Scope:** hibás D3313-E1; kizárólag meglévő képek, dokumentáció és nyilvános források / failed D3313-E1, existing images, documents and public sources only.

### 1. Összefoglalás / Executive summary

HU: 61 adatbázisrekord készült: 56 képi helyrekord és 5 nem lokalizált modell- vagy történeti típusjelölt. Ez nem 61 különálló, azonosított alkatrész: a 024/032 átfedhet, és egyes rekordok csoportot reprezentálnak. A bizonyossági megoszlás A: 5, A–: 1, B: 14, C: 39, D: 2. Elsődleges eredmény: a SCH5627-NS olvasható azonosítója, a Q1 és Q3 MOSFET-ek típusa, C1 felirata, a DR125-220 erős típusjelöltje, valamint két 1R2 kódú ellenállás feltételes értéke. Az ALC671 modellszinten igazolható, fizikai pozíciója nem.

EN: 61 database records: 56 photo-location records and five unlocalized model-level or historical candidates. This is not a count of 61 distinct identified parts: 024/032 may overlap and some records represent groups. Confidence distribution: A 5, A– 1, B 14, C 39, D 2. Principal findings: legible SCH5627-NS identifier, Q1 and Q3 MOSFET types, C1 marking, strong DR125-220 candidate and two conditionally decoded 1R2 resistors. ALC671 is documented at model level, not localized physically.

### 2. Adatforrások és módszer / Evidence and method

HU: A FUTRO_PROJECT_MASTER és a HW-001–006 kutatási dokumentumok, az archivált fotók és a két Fujitsu GitHub-tár 31 archivált fájlja képezte a kiindulást. Mind a 31 fájl Git blob azonosítója egyezett az élő tárról olvasottal (15 BIOS, 16 hardware). Ez az archivált állományok egyezését igazolja, nem az összes történeti műszeradat helyességét vagy a teljes Git-történetet. A friss IMG_1383.jpeg és a régebbi archivált képek összevetésével meghatároztuk a fotóhelyeket. A gyártói adatlapokból vett értékek specifikációk, nem a panelen mért értékek. Az eredeti képen meglévő sárga/piros jelölések történetiek, nem új bizonyítékok. Az áttekintő kép hátlapi azonosító matricái adatvédelmi okból ki vannak takarva a PDF-ben. A fotókoordináták képpixelek, nem mechanikai méretek. Nem történt hardverművelet vagy GitHub-írás.

EN: Starting evidence: FUTRO_PROJECT_MASTER, HW-001–006, archival photographs and 31 archived files from both Fujitsu repositories. All 31 Git blob IDs matched live read-only fetches (15 BIOS, 16 hardware). This establishes archived-file consistency, not correctness of historical measurements or completeness of Git history. Photo locations were mapped by comparing IMG_1383.jpeg with historical images. Manufacturer ratings are specifications, not measured board values. Existing yellow/red overlays are historical annotations, not new evidence. Rear I/O identification labels on the overview have been masked for privacy. Coordinates are image pixels, not mechanical measurements. No hardware operation or repository write was performed.

### 3. Új eredmények / New results

- **SCH5627-NS (002) — FACT:** olvasható SIO-felirat; a gyári rövid adatlap családszinten ismerteti a funkciókat. Az NS teljes lábkiosztása nincs igazolva; a P változat külön adatlapja nem használható helyettesítésként. / Legible SIO marking; vendor brief describes family functions. Full NS pinout unverified; P suffix pinout cannot substitute.
- **Q1 (029), Q3 (031) — FACT/conditional rating:** Infineon BSC0902NSI és BSZ065N03LS. N-csatornás 30 V típusok, 10 V kapufeszültségnél a megadott maximális RDS(on) 2,8, illetve 6,5 mΩ. Q2 (030) csak jelölt. / Both 30 V N-channel devices; maximum specified RDS(on) at 10 V gate drive is 2.8 and 6.5 mΩ respectively. Q2 remains a candidate.
- **C1 (032) — OBS/FACT:** FP 78Ch 561 2.5 felirat; 560 µF, 2,5 V névleges érték. Pontos sorozat, ESR, tényleges kapacitás, hálózat nem igazolt. / Marking supports 560 µF, 2.5 V rating; exact series, ESR, actual capacitance and net not confirmed.
- **Tekercsek / Inductors (003–010) — HYP:** két R45 = 0,45 µH jelölt, két R47 = 0,47 µH jelölt (nem 4,7 µH), két 3R3 = 3,3 µH jelölt. A DR125-220 felirat az Eaton DR125-220-R 22 µH, 39,6 mΩ névleges DCR értékével összeillik, de a suffix és tényleges gyártó/példány még nem igazolt. Az ötödik rekord felirata olvashatatlan. / Conditional code interpretations; DR125 marking matches Eaton catalog values, but suffix and manufacturer/specimen are unverified. Record 005 is unreadable.
- **Ellenállások / Resistors (043, 045) — HYP:** két külön fotóhelyen 1R2 jelölés, általános SMD-kód alapján 1,2 Ω; tűrés/teljesítmény/hálózat ismeretlen. / Two marked locations, 1.2 Ω by usual code; tolerance, power and nets unknown.
- **ALC671 (059) — FACT at product level:** Fujitsu S930 gyári adatlapja megnevezi; a fizikai IC nem lokalizált. / OEM model specification names it; physical IC not localized.
- **Dióda / Diode (044) — OPEN:** a kétvégű fekete alkatrész lehet dióda, ferrit vagy ellenállás; nem igazolt dióda, típus vagy polaritás nem adható meg. / Two-terminal black component could be diode, ferrite or resistor; diode identity and polarity cannot be claimed.

### 4. Korábbi következtetések korrekciója / Correction of historical conclusions

HU: A korábbi A/B padjelölések változott orientációja miatt az A/B név nem megbízható hálózatnév. A HW-005 15/17 kompatibilis megfigyelése és két ellentmondása nem bizonyít teljes hálózat-azonosságot. A C1 2,5 V névleges értéke nem bizonyítja az X01 hálózatának tápfeszültségét. Az S4 revízióból vagy 12 V-os kapcsolódó példából nem következik az E1 áramköre. A Nuvoton NCT5571D korábbi SIO-jelöltet a SCH5627-NS felirat cáfolja mint a megfigyelt SIO azonosítását; az RT8179A S4-en dokumentált, E1-en nem igazolt. A donor jelenléte az X01 helyén nem igazolja megfelelő értékét vagy épségét. A történeti fotók nem bizonyítják új sérülés kialakulását.

EN: Historical A/B pad orientation is inconsistent, so those names are not reliable net identifiers. HW-005's 15/17 compatible observations and two contradictions do not establish full net identity. C1's 2.5 V rating does not prove X01 rail voltage. S4 revision or related 12 V examples cannot establish the E1 circuit. The readable SCH5627-NS contradicts the earlier NCT5571D candidate as the observed SIO identity; RT8179A is documented on S4 only. Presence of an X01 donor does not establish correct rating or integrity. Historical photos do not establish new damage.

### 5. Keresési jegyzőkönyv / Search log and limitations

HU: Az angol gyártói adatlapok (Fujitsu, Infineon, Eaton, Macronix, Microchip, Richtek), német Fujitsu D3313 dokumentáció, lengyel Elektroda, orosz GECID és kínai nyelvű keresések kerültek áttekintésre. A lengyel eset és az orosz S4 ismertető csak rokon készülék/revízió. A tajvani TRIO kódtábla és kínai eredetű LCSC katalógus összehasonlító alkatrészforrás, nem E1 igazolás. Megbízható kínai nyelvű E1 alkatrésztérkép, gyári E1 boardview, teljes kapcsolási rajz és az adott példány hátoldalának eredeti makrói nem kerültek elő. További komponensek pontos értékei és teljes lábkiosztásai ezért nyitottak; nem tölthetők ki analógiával.

EN: English vendor datasheets (Fujitsu, Infineon, Eaton, Macronix, Microchip, Richtek), German D3313 documentation, Polish Elektroda, Russian GECID and Chinese-language searches were reviewed. Polish and Russian records describe related equipment/revisions only. Taiwan TRIO marking table and China-origin LCSC catalogue are comparison sources, not E1 verification. No reliable Chinese-language E1 component map, factory E1 boardview, complete schematic or original underside macro photographs of this specimen were retrieved. Exact remaining ratings and full pinouts are therefore open; analogies cannot fill missing fields.

### 6. Bizonyossági skála / Confidence scale

| Jel / Code | HU | EN |
|---|---|---|
| A | Olvasható azonosító vagy gyári dokumentum; az áramköri szerep külön igazolandó | Strong marking or OEM specification; circuit role separate |
| A– | Egyező típusjel/adatlap, változat nyitott | Strong candidate, exact variant open |
| B | Feltételes kódfejtés, történeti vagy modelladat | Conditional code, historical or model evidence |
| C | Csak fizikai hely/tokforma, pontos típus és érték nyitott | Photo location/package only; exact part and rating open |
| D | Rokon revízió vagy cáfolt történeti jelölt | Related revision or rejected historical candidate |

### 7. Teljes alkatrészjegyzék / Complete component register

A saját kutatási ID-k nem gyári pozíciószámok; a PDF és Excel ugyanazokat használja. Az ismeretlen mezők nem nullát jelentenek. / Research IDs are not factory designators; they are shared with PDF and Excel. Unknown fields do not mean zero.

#### 001 — SoC

- **Kategória / Category:** Processzor és grafika / Processor and graphics
- **Fotóhely / Photo location:** p. 1, (958, 516) px
- **Felirat / Marking:** Felirat takart / obscured
- **Típus / Part:** AMD GX-424CC
- **Érték / Rating:** 4 mag / cores; 2.4 GHz; 25 W TDP; Radeon R5E
- **Tok / Package:** BGA
- **Lábkiosztás / Pinout:** BGA ball map not verified / nem igazolt
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** P1 G1 D1 D15
- **Megjegyzés / Note:** Történeti konfiguráció, paszta takarja / historical configuration, paste obscures marking

#### 002 — U_SIO

- **Kategória / Category:** Beágyazott vezérlő, Super I/O / Embedded controller, Super I/O
- **Fotóhely / Photo location:** p. 1, (621, 758) px
- **Felirat / Marking:** SCH5627-NS
- **Típus / Part:** SMSC/Microchip SCH5627-NS
- **Érték / Rating:** 3.3 V I/O; LPC; WDT; power sequencing
- **Tok / Package:** QFP-128
- **Lábkiosztás / Pinout:** NS teljes pinout nem elérhető / full NS pinout unavailable
- **Bizonyosság / Confidence:** A
- **Forrásazonosítók / Source IDs:** P1 P4 D4
- **Megjegyzés / Note:** P4 jól olvasható; P változat nem azonos / P4 legible, P suffix not equivalent

#### 003 — régi 1 / old 1

- **Kategória / Category:** Teljesítménytekercs / Power inductor
- **Fotóhely / Photo location:** p. 1, (1100, 402) px
- **Felirat / Marking:** R45
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** 0.45 µH jelölt / candidate
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** P1 D12
- **Megjegyzés / Note:** Ferde; magtáp csak hipotézis / angled; core rail hypothetical

#### 004 — régi 2 / old 2

- **Kategória / Category:** Teljesítménytekercs / Power inductor
- **Fotóhely / Photo location:** p. 1, (992, 355) px
- **Felirat / Marking:** R45 / 1722
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** 0.45 µH jelölt / candidate
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** P1 D12
- **Megjegyzés / Note:** Második R45; hálózat nem igazolt / second R45; net unverified

#### 005 — régi 3 / old 3

- **Kategória / Category:** Teljesítménytekercs / Power inductor
- **Fotóhely / Photo location:** p. 1, (732, 443) px
- **Felirat / Marking:** nem olvasható / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1 D12
- **Megjegyzés / Note:** Kis tekercsszerű tok; a régi 3-as a közeli üres területre mutat / coil-like body; old 3 points nearby

#### 006 — régi 4 / old 4

- **Kategória / Category:** Teljesítménytekercs / Power inductor
- **Fotóhely / Photo location:** p. 1, (735, 535) px
- **Felirat / Marking:** R47
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** 0.47 µH jelölt / candidate
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** P1 D12
- **Megjegyzés / Note:** Nem 4R7 / not 4R7

#### 007 — régi 5 / old 5

- **Kategória / Category:** Teljesítménytekercs / Power inductor
- **Fotóhely / Photo location:** p. 1, (731, 713) px
- **Felirat / Marking:** R47
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** 0.47 µH jelölt / candidate
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** P1 D12
- **Megjegyzés / Note:** P4 közeli fényképen is látszik / also visible in P4

#### 008 — régi 6 / old 6

- **Kategória / Category:** Teljesítménytekercs / Power inductor
- **Fotóhely / Photo location:** p. 1, (611, 352) px
- **Felirat / Marking:** 3R3 / 1724
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** 3.3 µH jelölt / candidate
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** P1 D12
- **Megjegyzés / Note:** Hálózat és gyártó nyitott / net and maker open

#### 009 — régi 7 / old 7

- **Kategória / Category:** Teljesítménytekercs / Power inductor
- **Fotóhely / Photo location:** p. 1, (563, 510) px
- **Felirat / Marking:** 3R3 / 1724
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** 3.3 µH jelölt / candidate
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** P1 D12
- **Megjegyzés / Note:** Hálózat és gyártó nyitott / net and maker open

#### 010 — régi 8 / old 8

- **Kategória / Category:** Árnyékolt tekercs / Shielded inductor
- **Fotóhely / Photo location:** p. 1, (383, 562) px
- **Felirat / Marking:** DR125-220 / 00C617M?
- **Típus / Part:** Eaton/Coiltronics DR125-220(-R) jelölt / candidate
- **Érték / Rating:** 22 µH; 39.6 mΩ nominal DCR (candidate)
- **Tok / Package:** DR125 SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** A–
- **Forrásazonosítók / Source IDs:** P1 D8 D16
- **Megjegyzés / Note:** Sorozatfelirat és gyártói táblázat egyezik; utótag nem látható / series marking matches; suffix not visible

#### 011 — U? rear left

- **Kategória / Category:** Ismeretlen IC / Unknown IC
- **Fotóhely / Photo location:** p. 1, (369, 280) px
- **Felirat / Marking:** logó látszik / logo visible
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** QFN/QFP?
- **Lábkiosztás / Pinout:** Unknown
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Nem rendelhető biztosan ALC671-hez vagy LAN-hoz / no confirmed association

#### 012 — U? LAN area

- **Kategória / Category:** Ismeretlen IC / Unknown IC
- **Fotóhely / Photo location:** p. 1, (781, 220) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD IC
- **Lábkiosztás / Pinout:** Unknown
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Fizikai hely látható, funkció nem / location visible, function unknown

#### 013 — U? PCIe

- **Kategória / Category:** Ismeretlen IC / Unknown IC
- **Fotóhely / Photo location:** p. 1, (461, 548) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** QFP
- **Lábkiosztás / Pinout:** Unknown
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Közeli 22 µH tekercs; összekötés nincs igazolva / adjacent to 22 µH inductor; connection unverified

#### 014 — U? VRM

- **Kategória / Category:** Ismeretlen IC / Unknown IC
- **Fotóhely / Photo location:** p. 1, (1120, 496) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** QFN?
- **Lábkiosztás / Pinout:** Unknown
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** SoC jobb oldalán; RT8179A nem igazolt / right of SoC; RT8179A unverified

#### 015 — U? mSATA

- **Kategória / Category:** Ismeretlen IC / Unknown IC
- **Fotóhely / Photo location:** p. 1, (572, 666) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD IC
- **Lábkiosztás / Pinout:** Unknown
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** TPM felirat közelében; nem igazolt TPM / near TPM label, not confirmed TPM

#### 016 — U? bottom left

- **Kategória / Category:** Ismeretlen IC / Unknown IC
- **Fotóhely / Photo location:** p. 1, (492, 713) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD IC
- **Lábkiosztás / Pinout:** Unknown
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Nem jelölhető biztosan BIOS flashnek / not confirmed flash

#### 017 — Y? LAN

- **Kategória / Category:** Fémházas rezonátor / Metal-can resonator
- **Fotóhely / Photo location:** p. 1, (607, 286) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** metal can
- **Lábkiosztás / Pinout:** Unknown
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Frekvencia és bekötés ismeretlen / frequency and connection unknown

#### 018 — BZ

- **Kategória / Category:** Hangjelző jelölt / Buzzer candidate
- **Fotóhely / Photo location:** p. 1, (500, 839) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** round
- **Lábkiosztás / Pinout:** Unknown
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Helye biztos, működés nem / location clear, function untested

#### 019 — BAT

- **Kategória / Category:** RTC gombelem és foglalat / RTC coin cell and holder
- **Fotóhely / Photo location:** p. 1, (423, 865) px
- **Felirat / Marking:** felirat takart / obscured
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** coin cell
- **Lábkiosztás / Pinout:** Polarity/voltage not verified
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Nem minősítjük CR2032-nek címke nélkül / not confirmed CR2032

#### 020 — P01

- **Kategória / Category:** DC tápcsatlakozó / DC power jack
- **Fotóhely / Photo location:** p. 1, (1148, 95) px
- **Felirat / Marking:** —
- **Típus / Part:** Fujitsu D3313-E input
- **Érték / Rating:** 19 V nominal, ±10%
- **Tok / Package:** jack
- **Lábkiosztás / Pinout:** Polarity unknown / polaritás nem igazolt
- **Bizonyosság / Confidence:** A
- **Forrásazonosítók / Source IDs:** P1 D2
- **Megjegyzés / Note:** Gyári aljzatfeszültség, nem X01 értéke / input rating, not X01

#### 021 — SW

- **Kategória / Category:** Bekapcsológomb / Power switch
- **Fotóhely / Photo location:** p. 1, (746, 976) px
- **Felirat / Marking:** —
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** switch
- **Lábkiosztás / Pinout:** Contacts not mapped
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1 P4
- **Megjegyzés / Note:** Kék működtető / blue actuator

#### 022 — C? left

- **Kategória / Category:** Hengeres kondenzátor / Can capacitor
- **Fotóhely / Photo location:** p. 1, (459, 307) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** can
- **Lábkiosztás / Pinout:** Polarized candidate; polarity not mapped
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Érték nem olvasható / rating unreadable

#### 023 — C? centre

- **Kategória / Category:** Hengeres kondenzátor / Can capacitor
- **Fotóhely / Photo location:** p. 1, (567, 428) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** can
- **Lábkiosztás / Pinout:** Polarized candidate; polarity not mapped
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Érték nem olvasható / rating unreadable

#### 024 — C? R45

- **Kategória / Category:** Kondenzátor, piros tetejű / Red-top capacitor
- **Fotóhely / Photo location:** p. 1, (1073, 357) px
- **Felirat / Marking:** —
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** can
- **Lábkiosztás / Pinout:** Polarity not mapped
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Lehet C1 közeli rokon; pontos megfeleltetés nyitott / cross-photo matching open

#### 025 — C? 3R3

- **Kategória / Category:** Kondenzátor, piros tetejű / Red-top capacitor
- **Fotóhely / Photo location:** p. 1, (670, 337) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** can
- **Lábkiosztás / Pinout:** Polarity not mapped
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Nem feltételezünk azonos értéket / identical rating not assumed

#### 026 — C? mSATA

- **Kategória / Category:** Kondenzátor, piros tetejű / Red-top capacitor
- **Fotóhely / Photo location:** p. 1, (552, 574) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** can
- **Lábkiosztás / Pinout:** Polarity not mapped
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Érték nem igazolt / rating unverified

#### 027 — C? SoC

- **Kategória / Category:** Kondenzátor, piros tetejű / Red-top capacitor
- **Fotóhely / Photo location:** p. 1, (1076, 531) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** can
- **Lábkiosztás / Pinout:** Polarity not mapped
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Érték nem igazolt / rating unverified

#### 028 — C? USB3

- **Kategória / Category:** Kondenzátor, lila tetejű / Purple-top capacitor
- **Fotóhely / Photo location:** p. 1, (729, 217) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** can
- **Lábkiosztás / Pinout:** Polarity not mapped
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P1
- **Megjegyzés / Note:** Tápág ismeretlen / rail unknown

#### 029 — Q1

- **Kategória / Category:** N-csatornás teljesítmény-MOSFET / N-channel power MOSFET
- **Fotóhely / Photo location:** p. 2, (466, 387) px
- **Felirat / Marking:** 0902NSI
- **Típus / Part:** Infineon BSC0902NSI
- **Érték / Rating:** 30 V; RDS(on) max 2.8 mΩ @ VGS=10 V
- **Tok / Package:** SuperSO8 5×6 mm
- **Lábkiosztás / Pinout:** 1–3 S; 4 G; 5–8 D (conditional orientation)
- **Bizonyosság / Confidence:** A
- **Forrásazonosítók / Source IDs:** P2 P3 D5
- **Megjegyzés / Note:** Funkció/tápág nem igazolt / rail and function unverified

#### 030 — Q2

- **Kategória / Category:** N-csatornás teljesítmény-MOSFET / N-channel power MOSFET
- **Fotóhely / Photo location:** p. 2, (467, 647) px
- **Felirat / Marking:** 065N03…?
- **Típus / Part:** Infineon BSZ065N03LS jelölt / candidate
- **Érték / Rating:** 30 V; 6.5 mΩ max @ 10 V if match
- **Tok / Package:** PQFN 3.3×3.3
- **Lábkiosztás / Pinout:** 1–3 S; 4 G; 5–8 D (conditional orientation)
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** P2 P3 D6 H1
- **Megjegyzés / Note:** Elmosódottabb felirat / less legible marking

#### 031 — Q3

- **Kategória / Category:** N-csatornás teljesítmény-MOSFET / N-channel power MOSFET
- **Fotóhely / Photo location:** p. 2, (1010, 680) px
- **Felirat / Marking:** 065N03L
- **Típus / Part:** Infineon BSZ065N03LS
- **Érték / Rating:** 30 V; 6.5 mΩ max @ 10 V
- **Tok / Package:** PQFN 3.3×3.3
- **Lábkiosztás / Pinout:** 1–3 S; 4 G; 5–8 D (conditional orientation)
- **Bizonyosság / Confidence:** A
- **Forrásazonosítók / Source IDs:** P2 P3 D6
- **Megjegyzés / Note:** Pin 1 orientation not established / 1-es láb iránya nem igazolt

#### 032 — C1

- **Kategória / Category:** Polimer alumíniumkondenzátor / Polymer aluminium capacitor
- **Fotóhely / Photo location:** p. 2, (1030, 210) px
- **Felirat / Marking:** FP / 78Ch / 561 / 2.5
- **Típus / Part:** FPCAP family / sorozat nyitott
- **Érték / Rating:** 560 µF, 2.5 V
- **Tok / Package:** radial can
- **Lábkiosztás / Pinout:** Polarized; verify stripe / polaritás külön
- **Bizonyosság / Confidence:** A
- **Forrásazonosítók / Source IDs:** P2 P3 D7
- **Megjegyzés / Note:** 2.5 V névleges határ, nem sínmérés / rating not measured rail

#### 033 — X01

- **Kategória / Category:** Beépített donor, MLCC jelölt / Installed donor, MLCC candidate
- **Fotóhely / Photo location:** p. 2, (296, 788) px
- **Felirat / Marking:** jelöletlen / unmarked
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** C, V, dielectric unknown
- **Tok / Package:** 1210 candidate for original; donor unknown
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** P2 P3 H1
- **Megjegyzés / Note:** Original vs donor not equivalent; no power / eredeti és donor nem igazoltan azonos

#### 034 — P1–P2

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 2, (617, 805) px
- **Felirat / Marking:** jelöletlen / unmarked
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P2
- **Megjegyzés / Note:** Bal barna elem; kapacitás/feszültség/hálózat nyitott / left brown part; ratings and net open

#### 035 — P3–P4

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 2, (759, 814) px
- **Felirat / Marking:** jelöletlen / unmarked
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P2
- **Megjegyzés / Note:** Jobb barna elem; kapacitás/feszültség/hálózat nyitott / right brown part; ratings and net open

#### 036 — C? near Q2

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 2, (318, 617) px
- **Felirat / Marking:** jelöletlen / unmarked
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P2
- **Megjegyzés / Note:** Tokforma alapján / morphology only

#### 037 — C? large

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 2, (743, 527) px
- **Felirat / Marking:** jelöletlen / unmarked
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P2
- **Megjegyzés / Note:** Tokforma alapján / morphology only

#### 038 — C? small

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 2, (858, 500) px
- **Felirat / Marking:** jelöletlen / unmarked
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P2
- **Megjegyzés / Note:** Tokforma alapján / morphology only

#### 039 — C? right

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 2, (1043, 956) px
- **Felirat / Marking:** jelöletlen / unmarked
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P2
- **Megjegyzés / Note:** Tokforma alapján / morphology only

#### 040 — C? below C2 R

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 2, (974, 1143) px
- **Felirat / Marking:** jelöletlen / unmarked
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P2
- **Megjegyzés / Note:** Tokforma alapján / morphology only

#### 041 — C? below C2 R

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 2, (1119, 1168) px
- **Felirat / Marking:** jelöletlen / unmarked
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P2
- **Megjegyzés / Note:** Tokforma alapján / morphology only

#### 042 — C2

- **Kategória / Category:** Hengeres kondenzátor / Can capacitor
- **Fotóhely / Photo location:** p. 2, (727, 1184) px
- **Felirat / Marking:** Oldalfelirat takart / side unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** can
- **Lábkiosztás / Pinout:** Polarized candidate; polarity unknown
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P2 P3
- **Megjegyzés / Note:** Ne tételezd fel a feszültséget / no voltage assumption

#### 043 — R? Q1

- **Kategória / Category:** SMD ellenállás / SMD resistor
- **Fotóhely / Photo location:** p. 2, (272, 228) px
- **Felirat / Marking:** 1R2
- **Típus / Part:** Maker unknown
- **Érték / Rating:** 1.2 Ω (code interpretation)
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** P2 P3 D11
- **Megjegyzés / Note:** Nem mért érték; tűrés/teljesítmény nyitott / not measured; rating unknown

#### 044 — D?/FB?

- **Kategória / Category:** Kétvégű fekete SMD / Black two-terminal SMD
- **Fotóhely / Photo location:** p. 2, (931, 857) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P2 P3
- **Megjegyzés / Note:** Dióda/ferrit/ellenállás nem elkülöníthető / diode, ferrite or resistor unresolved

#### 045 — R? historic

- **Kategória / Category:** SMD ellenállás / SMD resistor
- **Fotóhely / Photo location:** p. 3, (1404, 650) px
- **Felirat / Marking:** 1R2
- **Típus / Part:** Maker unknown
- **Érték / Rating:** 1.2 Ω (code interpretation)
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** P3 D11
- **Megjegyzés / Note:** Második különálló 1R2; nincs új makróban / second separate part; outside new macro

#### 046 — Q? historic

- **Kategória / Category:** Ismeretlen teljesítménytok / Unknown power package
- **Fotóhely / Photo location:** p. 3, (1250, 466) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD power package
- **Lábkiosztás / Pinout:** Unknown
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P3
- **Megjegyzés / Note:** Q3 melletti különálló tok; nem azonosított / separate adjacent package

#### 047 — C? historic top

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 3, (1365, 155) px
- **Felirat / Marking:** jelöletlen / unmarked
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P3
- **Megjegyzés / Note:** Csak tokforma / morphology only

#### 048 — C? historic top

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 3, (1300, 140) px
- **Felirat / Marking:** jelöletlen / unmarked
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P3
- **Megjegyzés / Note:** Csak tokforma / morphology only

#### 049 — U? SIO near

- **Kategória / Category:** Ismeretlen kis IC / Unknown small IC
- **Fotóhely / Photo location:** p. 4, (379, 957) px
- **Felirat / Marking:** TI logó? / logo?
- **Típus / Part:** Unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** 16-pin?
- **Lábkiosztás / Pinout:** Unknown
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P4
- **Megjegyzés / Note:** Pontosan nem olvasható; nem azonosítjuk a tokot BIOS-ként / marking unclear

#### 050 — U? R47 near

- **Kategória / Category:** Ismeretlen kis IC / Unknown small IC
- **Fotóhely / Photo location:** p. 4, (423, 490) px
- **Felirat / Marking:** olvashatatlan / unreadable
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** QFN?
- **Lábkiosztás / Pinout:** Unknown
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P4
- **Megjegyzés / Note:** R47 közeli, kapcsolat nem igazolt / near R47, no net confirmed

#### 051 — USB-C row1

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 4, (662, 437) px
- **Felirat / Marking:** —
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P4
- **Megjegyzés / Note:** A hat elem külön rekord, nincs hálózat-hozzárendelés / six discrete parts, no assigned nets

#### 052 — USB-C 2

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 4, (695, 437) px
- **Felirat / Marking:** —
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P4
- **Megjegyzés / Note:** Tokforma / morphology only

#### 053 — USB-C 3

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 4, (725, 438) px
- **Felirat / Marking:** —
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P4
- **Megjegyzés / Note:** Tokforma / morphology only

#### 054 — USB-C 4

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 4, (661, 503) px
- **Felirat / Marking:** —
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P4
- **Megjegyzés / Note:** Tokforma / morphology only

#### 055 — USB-C 5

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 4, (695, 502) px
- **Felirat / Marking:** —
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P4
- **Megjegyzés / Note:** Tokforma / morphology only

#### 056 — USB-C 6

- **Kategória / Category:** MLCC jelölt / MLCC candidate
- **Fotóhely / Photo location:** p. 4, (725, 501) px
- **Felirat / Marking:** —
- **Típus / Part:** Ismeretlen / unknown
- **Érték / Rating:** Ismeretlen / unknown
- **Tok / Package:** SMD
- **Lábkiosztás / Pinout:** 2 végpont / 2 terminals
- **Bizonyosság / Confidence:** C
- **Forrásazonosítók / Source IDs:** P4
- **Megjegyzés / Note:** Tokforma / morphology only

#### 057 — U_SPI

- **Kategória / Category:** SPI BIOS flash / SPI BIOS flash
- **Fotóhely / Photo location:** Nem lokalizált / Unlocalized
- **Felirat / Marking:** történeti / historical
- **Típus / Part:** Macronix MX25L6473F-class
- **Érték / Rating:** 64 Mbit / 8 MiB; 2.65–3.6 V
- **Tok / Package:** 8 SOP historical
- **Lábkiosztás / Pinout:** 1 CS#, 2 SO/SIO1, 3 SIO2, 4 GND, 5 SI/SIO0, 6 SCLK, 7 SIO3, 8 VCC
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** G1 D3
- **Megjegyzés / Note:** Pontos fizikai hely és suffix nem igazolt / precise position and suffix not verified

#### 058 — U_LAN

- **Kategória / Category:** Ethernet vezérlő / Ethernet controller
- **Fotóhely / Photo location:** Nem lokalizált / Unlocalized
- **Felirat / Marking:** történeti / historical
- **Típus / Part:** Realtek RTL8111/8168G family
- **Érték / Rating:** 10/100/1000 Mb/s
- **Tok / Package:** G candidate QFN32
- **Lábkiosztás / Pinout:** G only: 33 GND; 28/29 crystal; 11/32 AVDD33; full diagram D10
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** G1 D10 D15
- **Megjegyzés / Note:** Konkrét suffix és fizikai hely nyitott / suffix and physical position open

#### 059 — U_AUDIO

- **Kategória / Category:** Audiokodek / Audio codec
- **Fotóhely / Photo location:** Nem lokalizált / Unlocalized
- **Felirat / Marking:** gyártói adatlap / OEM spec
- **Típus / Part:** Realtek ALC671
- **Érték / Rating:** HD audio
- **Tok / Package:** Unknown
- **Lábkiosztás / Pinout:** Exact pinout not obtained
- **Bizonyosság / Confidence:** B
- **Forrásazonosítók / Source IDs:** D1 D15
- **Megjegyzés / Note:** S930 gyári adatlap p.3; fizikai IC nincs azonosítva / product-level, physical IC not localized

#### 060 — U_VRM

- **Kategória / Category:** VRM vezérlő jelölt / VRM controller candidate
- **Fotóhely / Photo location:** Nem lokalizált / Unlocalized
- **Felirat / Marking:** S4 reference
- **Típus / Part:** Richtek RT8179A
- **Érték / Rating:** 5 V VCC (candidate only)
- **Tok / Package:** WQFN40 5×5
- **Lábkiosztás / Pinout:** 22 VCC, 37 PVCC, 29 EN, 31 PGOOD, 30 PGOODA, 41 GND; see D9
- **Bizonyosság / Confidence:** D
- **Forrásazonosítók / Source IDs:** D9 D13 D14 G2
- **Megjegyzés / Note:** S4 only; E1 not confirmed / az E1-en nem igazolt

#### 061 — NCT alternative

- **Kategória / Category:** Korábbi Super I/O jelölt / Former Super I/O candidate
- **Fotóhely / Photo location:** Nem lokalizált / Unlocalized
- **Felirat / Marking:** related variant
- **Típus / Part:** Nuvoton NCT5571D
- **Érték / Rating:** Unknown
- **Tok / Package:** Unknown
- **Lábkiosztás / Pinout:** Not applicable
- **Bizonyosság / Confidence:** D
- **Forrásazonosítók / Source IDs:** D14 G2 P4
- **Megjegyzés / Note:** SIO observed SCH5627-NS; no evidence for NCT on this specimen / SIO felirat cáfolja ezt mint azonosítást

### 8. Forrásjegyzék / Source registry

- **P1 — Saját archív fotó / own archive photo:** D3313-HW-002.pdf p.1 embedded photo; archival futro_tekercsek_jelolve.png. 1440×1080 rotated 90°; serial labels masked; original annotations yellow / eredeti sárga jelölések.
- **P2 — Saját makró / own macro:** IMG_1383.jpeg (1152×1536), 2026-12-20. New donor visible; no current electrical validation / donor látható, villamos igazolás nincs.
- **P3 — Saját archív makró / own historic macro:** D3313-HW-002.pdf p.2, FUTRO_S930_smd_padok_jelolve.jpg. Old A/B labels obsolete; old annotation not evidence of damage / A/B nem hálózatnév.
- **P4 — Saját archív makró / own historic macro:** D3313-HW-002.pdf p.3, embedded photo. SIO and R47; old red annotation / SIO és R47.
- **G1 — Firmware repo:** https://github.com/benczepeter001/fujitsu-d3313-bios-recovery. 15 archived files, live SHA matched / 15 egyező fájl.
- **G2 — Hardware repo:** https://github.com/benczepeter001/fujitsu-d3313-hardware-research. 16 archived files, live SHA matched / 16 egyező fájl.
- **D1 — Fujitsu S930 datasheet p.3:** https://asset.conrad.com/media10/add/160267/c1/-/en/002247684DS00/datenblatt-2247684-fujitsu-futro-s930-mini-desktop-amd-gx-424cc-4-x-24-ghz-4-gb-ram-16-gb-ssd.pdf. OEM model-level specification / gyártói modellszintű adat.
- **D2 — Fujitsu D3313 manual:** https://messtechnik-sachs.de/fileadmin/user_upload/downloads/D3313_Sx/Manual_D3313.pdf. E/G 19 V ±10%; connectors / csatlakozók.
- **D3 — Macronix MX25L6473F v1.3 p.6:** https://www.macronix.com/Lists/Datasheet/Attachments/8667/MX25L6473F%2C%203V%2C%2064Mb%2C%20v1.3.pdf. Pinout, data / lábkiosztás; exact suffix unresolved.
- **D4 — Microchip SCH5627 DS00001731A:** https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/00001731A.pdf. Product brief; full NS pinout unavailable / nem teljes lábkiosztás.
- **D5 — Infineon BSC0902NSI:** https://www.infineon.com/part/BSC0902NSI. Manufacturer product page & datasheet / gyártói adatlap.
- **D6 — Infineon BSZ065N03LS:** https://www.infineon.com/part/BSZ065N03LS. Manufacturer product page & datasheet / gyártói adatlap.
- **D7 — Nichicon FPCAP catalogue:** https://www.nichicon.co.jp/english/products/pdf/2009fpcap_catalog_all.pdf#page=40. Code decoding; exact series unknown / jelölés, sorozat ismeretlen.
- **D8 — Eaton DR125 SPICE reference:** https://www.eaton.com/content/dam/eaton/products/electronic-components/resources/product-data/eaton-equiv-spicesimple-dr125.pdf. DR125-220-R: 22 µH, DCR 39.6 mΩ.
- **D9 — Richtek RT8179A DS8179A-08:** https://www.richtek.com/assets/product_file/RT8179A/DS8179A-08.pdf. p.2–4 conditional pinout / feltételes.
- **D10 — Realtek RTL8111G(S) datasheet mirror p.9:** https://ftp.infania.net/pub/Windows%20Drivers/Realtek/NIC/RTL8111G%28S%29-CG_Datasheet_1.5.pdf#page=9. Only G variant, conditional / G változat.
- **D11 — DigiKey resistor marking guide:** https://forum.digikey.com/t/smd-resistor-code-surface-mount-resistor-part-markings/23908. Generic R decimal code / általános kódszabály.
- **D12 — TRIO inductor marking comparison (Taiwan):** https://zh-tw.trio.com.tw/uploadfiles/378/Products/SMD-Power-Inductors/SMD-Molding-Power-Choke/10x10-series.pdf#page=12. Reference only, no manufacturer match / példa, nem típusazonos.
- **D13 — Richtek and S4 review (RU):** https://ru.gecid.com/mmedia/fujitsu_evaluation_kit_d3313-s4/. Related S4 only / rokon változat.
- **D14 — Elektroda S720 no-start (PL):** https://www.elektroda.pl/rtvforum/topic3895701.html. No E1 confirmation / nincs E1 igazolás.
- **D15 — E1 S920 hardware inventory:** https://retrohw.wordpress.com/fujitsu-futro-s920/. E1 model; LAN family, CPU; not specimen / más példány.
- **D16 — Eaton DR125-220-R catalogue (CN-origin distributor):** https://www.lcsc.com/product-detail/C2638530.html. 22 µH; corroboration / megerősítés.
- **D17 — SCH5627P pinout (different suffix):** https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/00001996A.pdf#page=7. Do not transfer to NS / NS-re nem vihető át.
- **H1 — Prior research:** D3313-HW-001–006; FUTRO_PROJECT_MASTER.md. Prior records, not independent evidence / korábbi dokumentáció.

### 9. Nyitott kutatási kérdések / Open questions

HU: (1) X01 eredeti típus, érték, dielektrikum, feszültségtűrés és hálózat; donor azonosítás; (2) E1 ellenoldali fotó és a még olvashatatlan IC-jelölések; (3) pontos tekercsgyártók és passzív alkatrészspecifikáció; (4) pontos suffix-ek és a SCH5627-NS dokumentációja; (5) különálló diódák és azok polaritása; (6) 024/032 lehetséges azonosság és történeti helyrekordok geometriai megfeleltetése. A következő kutatási kör elsődlegesen dokumentációs. Az X01 feloldása előtt **feszültség alá helyezni tilos**. A működő FUTRO gépeken nem történt és nem javasolt művelet. A PET-AI-NEXTGEN érintetlen maradt.

EN: (1) X01 original type, value, dielectric, voltage rating and net; donor identity; (2) E1 reverse-side photo and unreadable IC markings; (3) exact inductor manufacturers and passive specifications; (4) suffixes and SCH5627-NS documentation; (5) discrete diodes and polarities; (6) possible identity of 024/032 and geometric matching of historical locations. Next round is documentation-first. **Do not energize** before X01 is resolved. No operations were performed or proposed on working FUTRO units. PET-AI-NEXTGEN remained untouched.

### 10. Kísérő fájlok / Companion files

- D3313-HW-007-BOM.xlsx — szűrhető alkatrészadatbázis / filterable component database
- D3313-HW-007-terkep-map.pdf — ötoldalas nyomtatható A4 fekvő fotótérkép / five-page printable A4 landscape photo atlas
- D3313-HW-007-alkatreszjegyzek.md — jelen dokumentum / this document
