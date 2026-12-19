# Archív kutatási feljegyzés — olvasási figyelmeztetés

Az alábbi a 2026-12-19-i kiindulási diagnosztikai jelentés publikálásra szánt, anonimizált változata (belső gépszerepek eltávolítva). Történeti dokumentum, nem az aktuális mérési terv: a [bizonyítéknyilvántartás](../EVIDENCE_REGISTER.md) és [helyreállítási napló](../docs/RESEARCH_JOURNAL.hu.md) később visszakeresett, ellentmondó értékekkel és a november 5-i közvetlen beszámolóval pontosítja. A GitHub korábbi forrásai a jelenlegi naplóhoz közvetlenül hozzáférhetővé váltak. Ne ismételd meg a történeti beavatkozásokat. Nincs új mérés vagy firmware-módosítás.

---

# Fujitsu FUTRO S930 / D3313-E1 — tápellátási kutatás és mérési terv
2026-12-19 | v0.1 | Nem hivatalos, forráskritikus diagnosztikai munkadokumentum

## Hatókör és biztonság

Kizárólag a meghibásodott példány vizsgálható. A működő FUTRO gépek megbontása, mérése, alkatrészdonorként használata kizárt. Ez nem gyári kapcsolási rajz, nem boardview és nem kész hibadiagnózis. Az egyedi nyák alkatrészpozíciói, összeköttetései és indulási sorrendje a rendelkezésre álló forrásokból nem állapíthatók meg teljes bizonyossággal.

A = E/E1 dokumentum vagy a konkrét vizsgált gépről dokumentált megfigyelés; B = rokon panellel alátámasztott, E1-en még nem ellenőrzött jelölt; C = általános műszaki hipotézis, igazolandó. Egy IC gyári adatlapja az IC tulajdonságait igazolja, nem annak beépítését a vizsgált panelbe.

## 1. Platform és dokumentáció

- A: Fujitsu D3313-E, AMD GX-424CC, Steppe Eagle, FT3b, Mini-ITX. A gyári kézikönyv 19 V névleges betápot, ±10% eltérést ír a D3313-E/G alaplapnál; a termék kézikönyve 19–20 V-os adaptert, konfigurációtól függően 2 vagy 3,25 A névleges áramot említ. A 19,33 V üresjárási mérés belefér, terhelési stabilitást nem bizonyít.
- A: az S930 és bizonyos S920 példányok azonos E1 jelű alaplapot használnak. Az alkatrészkatalógusban mindkét modellhez szerepel az S26361-D3313-E100. Az E1 teljes PCB-revíziója ettől még ellenőrizendő.
- A: Fujitsu 07/2015 kézikönyv, A26361-D3313-Z321-1-7419, 2. kiadás, az A/E/G közös csatlakozórajza. A DC dugó a hátlapi I/O mellett található; a processzor és a memória a felső részen; a Recover, elem, gomb, LED és buzzer a jobb alsó zónában (a kézikönyv tájolásával).
- B: TechNotes D3313-S v1.4 (12/2015), 97 oldal, 38. oldalon tápellátási blokkdiagram, 63. oldalon szenzorhelyek, 67. oldalon termográfia. A D3313-S változat rendelkezik 12 V-os belső köztes sínnel, onnan 5 V, 3,3 V és CPU-tápellátás; E1-re ez nem bizonyított, és a D3313-S 12 V-os külső betápengedélye NEM vihető át az S930-ra.
- Nyitott: E1 netlist, alkatrészjegyzék/BOM, gyári boardview, teljes kapcsolási rajz és igazolt panelmérőpontok nem kerültek elő. Orosz, német, lengyel, kínai és angol keresések mellett szlovák fotóforrás is előkerült. Nem állítható, hogy ilyen szervizdokumentum sehol nem létezik.

## 2. Fotóforrások

1. E1-ként azonosított S920 és GX-424CC: https://retrohw.wordpress.com/fujitsu-futro-s920/ — Disassembled galéria. Az oldal az E1 hardverazonosítót közli. Fotólinkek: 
   - https://retrohw.wordpress.com/wp-content/uploads/2024/07/img-20230616-112242757-mfnr.jpg?w=904
   - https://retrohw.wordpress.com/wp-content/uploads/2024/07/img-20230616-112250581-mfnr.jpg?w=1016
   - https://retrohw.wordpress.com/wp-content/uploads/2024/07/img-20230616-112305629-mfnr.png?w=985
   - https://retrohw.wordpress.com/wp-content/uploads/2024/07/img-20230616-120504060-mfnr.jpg?w=987
   - https://retrohw.wordpress.com/wp-content/uploads/2024/07/img-20230616-120509822-mfnr.jpg?w=760
   Ezek elérhető galériaforrások, nem hitelesített IC-makrofotók. A feliratok olvashatóságát és a nyákrevízió egyezését nem sikerült igazolni. Nem használhatók önmagukban egy mérőpont kijelölésére.
2. D3313-B fénykép (S720, NEM E1): https://www.parkytowers.me.uk/thin/Futro/s720/board.shtml
3. D3313-S4 orosz nyelvű hardverbemutató: https://ru.gecid.com/mmedia/fujitsu_evaluation_kit_d3313-s4/ — VRM-ről és RT8179A típusról beszámol.
4. Gyári panel-elrendezés: https://manuals.plus/fujitsu/d3313-industrial-mainboard-manual.pdf#page=2

## 3. Tápág-térkép (funkcionális, nem nyákrajz)

```
[A] 19 V DC bemenet
    |
[C] bemeneti biztosíték / MOSFET / túlfeszültség-védelem (kivitel ismeretlen)
    |
[B] köztes táp (12 V az S változaton, E1-en ellenőrizendő)
    +--> [B] 5 V rendszer / USB; a korábbi 5 V USB-mérés történeti adat
    +--> [B] 3,3 V rendszer, SIO, SPI táp? (E1 teljes elosztása ismeretlen)
    +--> [B] CPU VRM -> VDD és VDDNB (lehetséges RT8179A)
    +--> [C] memóriafeszültség / egyéb SoC-segédágak
[C] bekapcsolásvezérlés -> engedélyek, Power Good, reset -> SPI aktivitás -> POST
```

A vonalak nem az E1 bizonyított konkrét huzalozását, sorrendjét vagy készenléti állapotát jelzik. A 5 V USB táp megléte nem bizonyítja a 3,3 V, a CPU VRM vagy a POST működését.

| Funkció | Alkatrész / csatlakozó | Szint | Elvárt érték / megjegyzés |
|---|---|---|---|
| Betáp | külső DC aljzat | A | névleges 19 V; terhelés alatt is ellenőrizendő |
| Referenciaföld | DC negatív és azonosított GND | C az adott pontig | feszültségmentesen igazolandó; USB-ház nem automatikusan biztos mérőföld |
| Bemeneti védelem | F/Q/D jelölésű komponensek, ha valóban ilyenek | C | nincs azonosított pozíció |
| Köztes DC-DC | 12 V sín | B | rokon S panelen igazolt, E1-en nem |
| USB VBUS | külső USB táp | A funkció | névleges 5 V; standby állapotfüggő |
| 3,3 V sín | DC-DC/LDO, ismeretlen | B | E1 készenléti és kapcsolt ágai nem azonosítottak |
| CPU VDD/VDDNB | RT8179A típusjelölt | B | SVI2 által programozott, nem fix feszültség |
| RAM | DDR3/DDR3L | A technológia/C sín | típustól függően 1,5/1,35 V; nem fix E1 standby érték |
| SPI | MX25L6473F-osztály | A dokumentált példány, pontos suffix ellenőrzendő | 2,65–3,6 V gyártói tartomány; névleg 3,3 V |
| Bekapcsolási felügyelet | Nuvoton NCT5571D típusjelölt | B | D3313 családra említett, E1-en fotós bizonyítás nincs |
| RTC | elem és RTC áramkör | C | névleges 3 V, elem pontos típus/polaritás alapján |
| LAN | Realtek RTL8111/RTL8168G család | A saját esettanulmány | nem elsődleges tápdiagnosztikai cél |

## 4. RT8179A: alkatrészszintű jelölt

A Richtek RT8179A egy 40 kivezetéses, 5×5 mm WQFN tokú AMD SVI2 kétkimenetű vezérlő. Egy VDD és egy VDDNB fázist vezérel; nem két párhuzamos CPU-magfázis. A D3313-S4 független bemutatójában megnevezik, de az E1-en nem igazolt. A tokon keresendő: RT8179A / GQW. Más suffix vagy RT8179B/C esetén az adott IC saját adatlapja szükséges.

| Láb | Jel | Diagnosztika (csak típusazonosítás után) |
|---|---|---|
| 22 | VCC | vezérlő 5 V táp |
| 37 | PVCC | meghajtótáp; tipikus kapcsolásban 5 V |
| 29 | EN | logikai magas ≥2 V, alacsony ≤0,8 V |
| 31 | PGOOD | VDD visszajelzés, nyitott drain |
| 30 | PGOODA | VDDNB visszajelzés, nyitott drain |
| 5, 26 | VSEN, VSENA | kimeneti érzékelés; mérni inkább igazolt kimeneti kondenzátoron |
| 12 | VDDIO | SVI jelreferencia, memória interfész táp |
| 13 | PWROK | rendszer állapotjelzése, SVI üzem feltétele |
| 21 | OCP_L | túláramjelzés, open drain |

PGOOD magas szintjét a konkrét felhúzás határozza meg; nincs igazolt E1 fix PGOOD-feszültség. EN magas, de kimenet nélkül: bemeneti teljesítménytáp, VCC/PVCC, MOSFET, terhelés és védelmek vizsgálandók, nem automatikusan hibás vezérlő. EN alacsony: előző vezérlési lánc vizsgálandó, nem szabad kívülről jelet ráadni. A WQFN tok lábai feszültség alatt kézi mérőcsúccsal nem mérendők; előbb kapcsolódó kondenzátor/ellenállás vagy tesztpad igazolása szükséges.

## 5. Macronix flash: első valóban azonosítható IC

A felhasználó korábbi nyilvános firmware-esettanulmánya MX25L6473F-osztályú 8 MiB SPI flash eszközt dokumentál. Az MX25L6473F gyártói adatlapja szerint a 8 kivezetéses tok lábai: 1 CS#, 2 SO/SIO1, 3 SIO2, 4 GND, 5 SI/SIO0, 6 SCLK, 7 SIO3, 8 VCC. Mielőtt használjuk, olvassuk le a hibás panel tényleges IC-feliratát, a tokot és az 1-es láb jelét. Tápfeszültség vizsgálat lehetőleg a hozzá tartozó igazolt hidegítő kondenzátoron. A CS#/SCLK aktivitásához oszcilloszkóp/logikai analizátor kell; multiméterrel nem diagnosztizálható. Ne csatlakoztassunk CH341A-t az alaplap külső tápellátásával egyidejűleg.

A korábbi firmware-vizsgálat két egyező kiolvasást, 127/128 egyező blokkot és sikeres helyreállítást dokumentál. Ez nem igazolja a jelenlegi firmware állapotát, de indokolja, hogy a mostani teljes leállás diagnosztikája ne újraírással induljon. A nyilvános saját esettanulmány a sikeres OEM/MAC helyreállítást és külön mSATA-problémát írja le; nem bizonyítja a későbbi tápellátási hiba okát.

## 6. Korábbi hibák értékelése

Korábbi beszélgetés szerinti, jelenleg újra nem mért adatok: újrapasztázást követő 8–10 s kikapcsolás; később LED nem világít / korábban pulzált; egy időpontban USB-n 5 V; BIOS recovery utáni működés, forrónak érzett hűtőborda, újabb leállás; üresjárás 19,33 V; betáp 1,04 kΩ; eltávolított MLCC helyén egy pad USB-házhoz 0,1 kΩ, másik OL; USB-ház–furat 0,08 Ω. Az eredeti mérési állapot és fotó nem áll rendelkezésre.

- Üresjárati feszültség nem igazolja az adapter terhelési stabilitását.
- 1,04 kΩ nem tipikus kemény zárlat az adott mérési feltételek mellett, de nem zárja ki a terhelés alatt fellépő hibát vagy más sín zárlatát.
- 0,1 kΩ = 100 Ω, nem 0,1 Ω. Nem tekinthető zárlatnak pusztán ebből.
- A kiforrasztott kondenzátor padjain kapott értékek nem azonosítják a tápágat, a polaritást, a hiányzó alkatrész szerepét vagy a kondenzátor hibáját. A hiányzó alkatrész tisztázása és esetleges szakszerű visszaállítása nélkül ne kapcsoljuk be a panelt.
- A 4R7 jelölés általában 4,7 µH induktivitásra utal tekercseken; nem mondja meg, hogy 12 V, 5 V, 3,3 V vagy egyéb sín része. A DC-DC kapcsolócsomópont és a szűrt kimenet nem azonos; nem szabad találomra mérni.
- Forró hűtőborda nem azonos mért SoC-hőmérséklettel vagy túlfeszültséggel. Lehet normál hőátadás, de a körülmények indokolják a hűtőrögzítés, szigetelés, lehetséges PCB-sérülés ellenőrzését. A rokon S modell gyári technikai jegyzete figyelmeztet a hűtő hátlapjának szigetelésére.
- A korábbi sikeres boot miatt egy egyszerű, kezdetektől fennálló teljes CPU-halál kevésbé illik az első incidenshez; későbbi SoC-hibát azonban nem zár ki.

## 7. Diagnosztikai sorrend — megállási kapuk

M0 (áramtalanítva): csak a HIBÁS panelről felülnézeti és hátoldali kép, pontos típusszám/revízió, DC aljzat környéke, nagy tekercsek és IC-k felirata, eltávolított MLCC helye, BIOS chip és gomb környéke. Hűtőt nem kell most eltávolítani. ESD védelem, tápegység leválasztva. Ne mozgassunk alkatrészt a jobb fotóért.
M1: azonosítsuk és dokumentáljuk a hiányzó MLCC-t, esetleges sérülést, elszíneződést, hűtő alátét/hátlap és leszakadt elemek állapotát. Amíg ez nincs tisztázva, ne történjen újbóli bekapcsolás.
M2: külső adapter vizsgálata önálló, megfelelő DC terhelésvizsgálóval vagy kompatibilis, ismerten jó külön tartalék adapterrel; a működő gépek adaptereit sem kell elvenni. Adapterházat ne nyissuk ki. Árammérőt ne kapcsoljunk párhuzamosan a betápra.
M3: feszültségmentes panelen a GND és a DC bemenet, védelmi elemek azonosítása, mérővezeték-ellenállás feljegyzése, DC sínek feltérképezése. A lehetséges mérési pontokat fényképen és folytonossági vizsgálattal igazoljuk. Nem tekintünk minden alacsony ellenállású CPU-ágat hibásnak.
M4: ha a panel ép és a mérési pontok igazoltak, hűtéssel/áramkorlátozással egy rövid, kontrollált bekapcsolási megfigyelés. Betáp, fogyasztás, USB VBUS külső USB-mérővel, SPI táp, opcionálisan igazolt 12/5/3,3 V ágak. Áramkorlát elérése, szokatlan melegedés, szag, füst vagy feszültségtúllépés esetén azonnal leállítás. A hűtőborda nélküli indítás, vak feszültséginjektálás, áthidalás, hőlégfúvó, reflow tilos.
M5: csak ezután CPU VRM EN/PGOOD/kimenetek (igazolt IC és hozzáférési pontok esetén) és oszcilloszkópos reset/SPI vizsgálat. Rövid pulzusok vagy összeomlások DMM-mel nem zárhatók ki.
M6: a bizonyított hibahely alapján javítási döntés. Nincs alkatrészcsere mérési bizonyíték nélkül.

| Jelenség (jövőbeli mérés) | Első vizsgálati irány |
|---|---|
| adapter kimenete esik terhelésnél | adapter, túláram, bemeneti lánc — elkülönítendő |
| 19 V jelen, de igazolt bemeneti védelem után nincs | csatlakozó, biztosíték, MOSFET/vezérlés, nem rövidrezárás |
| igazolt standby táp hiányzik | készenléti DC-DC, engedélyezés, terhelés |
| standby táp jó, nincs bekapcsolási parancs | gomb, SIO, reset/állapotlogika |
| VRM VCC jó, EN alacsony | előző vezérlési lánc |
| VRM engedélyezett, kimenet hiányzik | teljesítménytáp, VRM, MOSFET vagy kimeneti terhelés |
| kimenetek felállnak, majd esnek | sorrend, védelem, PGOOD, hő/terhelés; szkópos időzítés |
| tápok stabilak, POST nincs | reset, órajel, SPI, memória vagy SoC |

## 8. Nemzetközi hibajelentések

- Lengyel Elektroda, 2022, S720: bekapcsolásra nincs reakció, meghajtó LED világít. Tápegység vizsgálatát és NCT5571D típust említik. A szerző végül kidobta a gépet, nem született igazolt javítás. A fórum 5 V-os adapterre tett korábbi spekulációja téves/ellentmond a gyári 19 V adatnak.
- Orosz nyelvű GECID, D3313-S4: RT8179A vezérlő azonosítása, nem javítási eset. A lengyel fórum ugyanerre a bemutatóra utalhat, ezért nem külön független E1-bizonyíték.
- Jimmy Thew, D3313-S13 alaplapot használó Allen & Heath eszköz: BIOS helyreállítási útmutató, nem igazolt S930 VRM-javítás.
- Nem találtam E1-es, azonos tünetű, egy konkrét MOSFET/IC cseréjével igazolt sikeres javítást. A német hibás géphirdetések nem szervizbizonyítékok.

## 9. Forrásjegyzék

1. Fujitsu Mainboard D3313 short description: https://support.ts.fujitsu.com/Search/SWP1136296.asp
2. Fujitsu D3313 kézikönyv, 07/2015: https://manuals.plus/fujitsu/d3313-industrial-mainboard-manual.pdf ; alternatív tükör: https://messtechnik-sachs.de/fileadmin/user_upload/downloads/D3313_Sx/Manual_D3313.pdf#page=9
3. Fujitsu FUTRO specifikáció: https://sp.ts.fujitsu.com/dmsp/Publications/public/client-computing-devices-product-facts.pdf#page=23 ; használati útmutató: https://www.tonimercer.com/assets/pdf/fujitsu-futro-s920/thin-clients-fujitsu-futro-s920-operating-manual.PDF#page=67
4. Alkatrészkatalógus (kereskedő, nem gyári javítási adat): https://recambiosfujitsu.com/en/components-446/futro-s930.html és https://recambiosfujitsu.com/en/components-445/futro-s920.html
5. E1 S920 fotógaléria: https://retrohw.wordpress.com/fujitsu-futro-s920/
6. Fujitsu TechNotes D3313-S, v1.4: https://notes.andreasalvatori.dev/media/documents/v14-mini-itx-d3313-s4-s5-s6-12-2015.pdf#page=38 ; szenzorhelyek #page=63, termográfia #page=67. S modell, nem E1.
7. D3313-S4 áttekintés: https://ru.gecid.com/mmedia/fujitsu_evaluation_kit_d3313-s4/
8. Richtek RT8179A: https://www.richtek.com/assets/product_file/RT8179A/DS8179A-08.pdf (3–4. oldal, 19. oldal, 25–27. oldal)
9. AMD Family 16h Models 30h–3Fh BKDG: https://www.amd.com/content/dam/amd/en/documents/archived-tech-docs/programmer-references/52740_16h_Models_30h-3Fh_BKDG.pdf#page=54
10. Macronix MX25L6473F v1.3: https://www.macronix.com/Lists/Datasheet/Attachments/8667/MX25L6473F%2C%203V%2C%2064Mb%2C%20v1.3.pdf#page=6 ; gyártói összevetés https://www.macronix.com/Lists/ApplicationNote/Attachments/2152/AN0864V6-The%20Comparison%20of%20Macronix%20MX25L64xx6_F_E.pdf#page=2
11. D3313 család, SIO típus közösségi forrása: https://15h.org/index.php/D3313 ; Debian lm-sensors https://sources.debian.org/src/lm-sensors/1%3A3.6.0-7/prog-detect/sensors-detect/
12. Elektroda S720: https://www.elektroda.pl/rtvforum/topic3895701.html
13. D3313-S13 BIOS-helyreállítás: https://www.eventprof.co.uk/repair-guides/gld-112-gld-80-white-screen-of-death-repair-guide/
14. Felhasználó saját korábbi esettanulmánya (tüköroldal, nem közvetlen GitHub-ellenőrzés): https://githubhelp.com/benczepeter001/fujitsu-d3313-bios-recovery

## 10. Következő lépés

Elsőként kizárólag fotók a hibás alaplapról, mérés nélkül. A fotókon rögzítjük a saját azonosítókat (P01 DC, P02 GND, L01... tekercsek, U01... IC-k), a gyári pozíciójelölést ha olvasható, a feliratokat, a forrásokat és bizonyossági szintet. Minden későbbi méréshez fotón jelölt konkrét pont, műszerbeállítás, állapot, elvárt eredmény és leállítási feltétel kell. Az E1 alkatrészszintű térkép csak ekkor válik valódi, fizikailag visszaellenőrizhető mérési térképpé. Eddig egyetlen működő gépet sem szükséges érinteni.
