# Helyreállítási és hibafeltárási napló — Fujitsu FUTRO S930 D3313-E1

**Kiindulási állapot: 2026. december 19.** Ez független, egyetlen meghibásodott példányt vizsgáló kutatás, nem gyári szervizutasítás. A napló retrospektív rekonstrukció: a dátumok a visszakeresett bejegyzésekhez kötődnek, nem feltétlenül egy-egy esemény pontos időpontjához. A 19. decemberi dokumentumkészítés során új fizikai mérést nem végeztünk. A feltüntetett korábbi eredmények igazolhatóságát a [bizonyítéknyilvántartásban](../EVIDENCE_REGISTER.md) részletezzük. A [forrásjegyzékben](../SOURCES.md) szereplő S01–S14 azonosítók a hivatkozásokat jelölik. A működő más példányok megbontása vagy mérése kizárt.

## 1. Az első meghibásodás: mechanikai előzmények, 2026. október 16–18.

A Fujitsu FUTRO S930 D3313-E1 alaplap AMD GX-424CC integrált processzorral, eredetileg R1.10.0 BIOS-szal működött. A processzor hűtésén végzett munka után a gép indítási problémái kezdődtek. A visszakeresett beszámolók szerint előbb rövid ideig működött, majd leállt, később már POST-ot sem ért el. A kék LED gyors pulzálását és halk ismétlődő hangot a felhasználó később is jelentette. A hűtő hátlapi rögzítőlemezének elmozdulása és a rögzítési nyomás is felmerült.

A vizsgálat kérdése az volt, hogy a gép nem indulásának oka firmware-állapot, tápellátási probléma vagy mechanikai sérülés lehet-e. A pasztázás és a meghibásodás időbeli kapcsolata gyanúra adott okot, de sem a SoC hőmérsékletéről, sem a nyák hajlásáról, sem az adott pillanat feszültségeiről nem áll rendelkezésre ellenőrzött nyers felvétel. Nem állíthatjuk tehát, hogy a paszta vagy a hűtő károsította az alaplapot.

A háttértár eltávolítása és különböző memória-konfigurációk kipróbálása a korábbi beszámolók alapján nem hozott stabil helyreállítást. RAM nélkül is előfordult a LED-ritmussal összefüggő hang; ez nem egyértelmű gyári hibakód. A hűtő felfekvésének és a paszta mennyiségének ellenőrzése önmagában nem diagnosztizált egy konkrét elektromos hibát.

A mai tanulság: a mechanikai előzmények, a LED és a buzzer viselkedése fenntartja a hardveres hipotézist, de nem nevez meg hibás alkatrészt. Az első új vizsgálat a kikapcsolt, hibás panel sérülésének és jelöléseinek dokumentálása, nem újabb hűtőbontás.

**Bizonyíték:** E01, E08, E12. **Forrás:** S01 §§3–4, S12; gyártói referencia S02, S04.

## 2. A firmware ellenőrzése és sikertelen recovery-kísérletek, október 17–23.

Az indítási zavar miatt először azt szerettük volna tisztázni, hogy a BIOS-kód sérült-e. A D3313-E1/E1x megjelölés és a korábbi R1.10.0 verzió a kiindulópont. A firmware-csomagok között az E1 és a G1 különböző változatok; a típuskód egyezése fontosabb, mint az azonos alaplapcsalád vagy a verziószám. Az eredeti R1.10.0 csomag keresése nem hozott ellenőrizhető nyilvános letöltést a visszakeresett bejegyzés szerint. A rokon S-változat helyreállítási eljárását tanulmányoztuk, de ez nem jelent cross-flash engedélyt.

A korábbi vizsgálat során CH341A programozót és SOIC8 csatlakozást alkalmaztak a Macronix 64 Mbit-osztályú flash kiolvasására. Windows alatt több eszköz- és illesztőprogram-kombinációt próbáltak; USB-könyvtárhiba is szerepel a publikált naplóban. A sikeres olvasás után két, egymással teljesen egyező 8 388 608 bájtos másolat állt rendelkezésre. A mentés megőrzése és hashelése megelőzte a módosítást. Az ellenőrzőösszegek dokumentáltak az E03–E04 rekordban; most nem számoltuk újra a nyers állományokat.

A gyári E1 R1.16.0 összehasonlító ROM 128 darab 64 KiB blokkra osztva 127 egyező blokkot mutatott. Az egyetlen eltérő terület a 0x440000–0x44FFFF tartomány volt. A UEFI-struktúra elemzése 8 érvényes firmware volume-ot, 84 FFS-fájlt és a korábbi jelentés szerint nulla hibás FV-fejlécet, illetve FFS-ellenőrzőösszeget talált. Ennek jelentősége, hogy nem látszott kiterjedt sérülés az összehasonlított mentésben; a BIOS elektromos hozzáférhetősége, állapotfüggő hibája és a jelenlegi tartalom ettől még nem igazolt.

A helyreállítás nem volt elsőre sikeres. Normál USB-s DOS-frissítést nem lehetett befejezni, mert a gép nem jutott el POST-ig. A J5–6 recovery jumperrel és gyökérbe helyezett E1 ROM-mal is volt olyan próbálkozás, amely képet és felismerhető sikerjelzést nem adott. Több pendrive és RAM-konfiguráció előkerült. A halk, gyors hangot nem minősítettük sikeres BIOS-recovery kódnak. Egyes korábbi összefoglalók különböző napokra helyezték az első sikeres recovery-t; a mostani napló nem választ önkényesen pontos időpontot.

A későbbi sikeres helyreállítási szakaszban megfelelő recovery adathordozó és jumper mellett hosszú–hosszú–rövid–rövid hangjelzés szerepel, majd visszatért a POST és elindult a Debian. Ez azt bizonyítja a korábbi szakaszban, hogy a gép képes volt ismét bootolni — nem azt, hogy minden hardverhiba megszűnt.

**Bizonyíték:** E03–E05. **Forrás:** S01 §§5–15, S12, S02. Nem végzünk új firmware-írást a jelen elektromos hiba tisztázása előtt.

## 3. Az OEM-identitás helyreállítása: miért nem volt elegendő a sikeres BIOS-boot?

Az E1 rendszer egy sikeres firmware-recovery után ismét működött, de a korábbi gyári hálózati identitás eltűnt. A BIOS-ban nullás MAC-mező és a Linuxban tartós cím hiányára utaló diagnosztika szerepelt. A Linux generálhatott ideiglenes címet, de ez nem a gyári Ethernet-identitás visszaállítása volt.

A kutatási kérdés ezért különvált: vajon a Realtek RTL8111/RTL8168G-családba tartozó vezérlőben tárolt EEPROM vagy eFuse, esetleg az alaplapi UEFI OEM-területe szolgáltatja a gyári címet? A korábbi nyilvános napló Realtek DOS-diagnosztikát, sikertelen vagy nem támogatott külső EEPROM-olvasási útvonalakat, valamint eFuse-vizsgálatot ismertet. Az eFuse írásszámlálója dokumentáltan nulla volt, a releváns terület pedig FF állapotot mutatott. Az eFuse megírását tudatosan mellőzték: egy visszafordíthatatlan új programozás nem reprodukálta volna bizonyíthatóan az eredeti provisioninget.

Az eredeti SPI mentés OEM-blokkjában megtalálható volt az eredeti azonosító; a gyári és a recovery utáni állományban ennek megfelelő mező FF értékű volt. A működő recovery utáni állományból készített javítási jelölt csak a bizonyíték által indokolt 64 KiB blokkot cserélte vissza, nem az egész 8 MiB történeti állományt. A korábbi napló szerint a flashrom-ellenőrzés és a hidegindítás után az eredeti gyári Ethernet-identitás visszatért.

Ez a kutatás az egyik legerősebb korábbi eredmény, mert több független vizsgálat és egy célzott módosítás szorosan összekapcsolható. Az eredményt azonban nem terjesztjük ki minden D3313-ra, és nem állítjuk, hogy a későbbi tápellátási leállást firmware okozta. A külön 16 GB-os mSATA-felismerési probléma is nyitva maradt. Ebben a nyilvános projektben az eredeti MAC, UUID, sorozatszám és nyers SPI-állomány nem szerepel.

**Bizonyíték:** E04–E07, E18. **Forrás:** S01 §§16–34. Az eredeti projekt változatlanul elérhető.

## 4. A későbbi elektromos hibák, október 25–29. és november 5.

A FUTRO S930 E1 történetében egy későbbi, eltérő jellegű leállásról is beszámolt a tulajdonos. A processzor hűtőbordáját igen forrónak érezte, a gép működés közben leállt, és az áramtalanítás, lehűlés sem eredményezett megbízható indulást. A hőérzet nem műszerrel mért hőmérséklet. A hűtőborda melegsége önmagában akár jó hőátadást is jelenthet; nincs megfelelő bizonyíték SoC-túlfeszültségre vagy a chip tönkremenetelére.

Az egyik, rögzítőfurathoz közeli barnás SMD alkatrész gyanússá vált. Egy október 29-i korábbi asszisztensi összefoglaló szerint az elem melegedett, 1210 méretű MLCC-nek tűnt, eltávolítás után pedig a gép egyszer elindult. Nem maradt előttünk az alkatrész eredeti makrofotója vagy vizsgálata, így a típus és az egyszeri indulás oksági kapcsolata nem igazolt. Ugyanezen összefoglalás 0,01–0,02 ohmos értéket említett az egyik pad és az USB-ház között; a decemberi összegzés ehelyett 0,1 kΩ (100 Ω) értéket, a másik oldalnál OL-t rögzített. A kettő nem tekinthető ugyanannak a mérésnek. A műszer üzemmódja, az időpont, a referenciaföld és a mérővezeték saját ellenállása nem ellenőrzött. Az OL ellenállásmérés és a sípolás egy korábbi összefoglalóban együtt is szerepel, ezért nem vonunk le egyértelmű kondenzátor-diagnózist.

A november 5-i felhasználói bejegyzés fontos újrapontozás: A pad = 0 V, B pad = 18,77 illetve 19,21 V; a jelzett sípolás közben a bemeneti sín nem omlott össze. Ez már valószínűbbé teszi, hogy az üres hely a betáp környezetében van. Nem bizonyítja azonban, hogy a hiányzó alkatrész pufferkondenzátor, TVS vagy más funkciójú elem, és nem igazolja az adapter egészének terhelhetőségét. A korábbi 10 µF/50 V pótlási ötlet ezért nem indokolt part-azonosítás nélkül. Az általános donorrajzok kondenzátorértékei nem a Fujitsu E1 BOM-jának bizonyítékai.

A 19,33 V üresjárási adaptermérés és az egykor mért 5 V USB-táp szintén történeti adat. Az 1,04 kΩ betápellenállás nem támaszt alá nyilvánvaló kemény zárlatot az akkori mérési feltételek mellett, de nem zárja ki más ág vagy feszültségfüggő terhelés hibáját. A 4R7 jelölésű tekercsen tervezett vizsgálatot hozzáférési akadály miatt elhalasztottuk; a jelölés alapján nem állapítható meg a tápág.

**Döntés:** nincs új bekapcsolás, amíg az X01 hiányzó alkatrész helye és szerepe nem tisztázott. A szerelési sorrend és a megfigyelések pontatlanságait nem tüntetjük el. **Bizonyíték:** E08–E12. **Forrás:** S12; a későbbi kutatásban S02, S04.

## 5. Új forráskutatás: hogyan lett a feltételezésből ellenőrizhető kutatási terv?

A december 19-i mélykutatás az E1 gyári elrendezési rajzát és a rokon S-panel gyári mérnöki dokumentációját kereste. Az E1-hez teljes kapcsolási rajzot vagy boardview-t nem találtunk. Az alkatrészkatalógusok és egy E1-ként azonosított S920 fotógaléria kiszélesítette a referenciaforrásokat, de az azonos processzor és típusjel nem feltétlenül jelent egyező nyákrevíziót.

A D3313-S TechNotes 38. oldala 12 V belső köztes tápot és további 5 V, 3,3 V és magfeszültség-átalakítást tárgyal. Az E-változat saját dokumentált külső betápja 19 V névleges értékű. A 12 V architektúrát ezért jelöltként, nem E1 igazolt hálózatként használjuk. Az S4 független bemutatójában szereplő Richtek RT8179A AMD SVI2 kompatibilis, két kimenetű VRM vezérlő. Az adatlapból feltételesen felállítható a VCC–EN–kimenet–PGOOD kérdéssor, de először az IC tényleges feliratát és bekötését kell megismerni. A Nuvoton NCT5571D közösségi hivatkozás szintén csak jelölt.

A lengyel S720 hibajelentésben a készülék nem indult, a meghajtó LED világított. Tápegységgyanú merült fel, de a készüléket végül kidobták. Ez negatív eredmény, nem dokumentált megoldás. A S13 alaplapot használó audioeszköz BIOS-recovery esete analóg firmware-példa, nem S930 elektromos javítás. Az orosz S4-bemutatóra utaló más forrásokat nem számítjuk önálló E1 bizonyítéknak.

Az új térkép ezért szándékosan kondicionális. A korábban elkövetett módszertani hiba az volt, hogy a mérőpont funkcióját nem mindig tudtuk megmondani a mérést megelőzően; így egy kapott érték kevés információt hordozott. A következő kísérlet csak igazolt pontokról és megállási kritériumokkal indul.

**Bizonyíték:** E13–E17. **Forrás:** S02–S11, S13, S14. Lásd [alkatrésztérkép](../COMPONENT_MAP.md), [tápellátási térkép](POWER_RAIL_MAP.md).

## 6. Következő kísérlet: a fotóalapú kiindulási állapot kialakítása

A hibás D3313-E1 most nem tekinthető üzembiztos gépnek, és az elektromos hiba még nincs behatárolva. Az első mérföldkő nem újabb próbaindítás, hanem egy követhető nyáktérkép. A hibás panelről áramtalanított állapotban elérhető felületeket, DC aljzat környékét, tekercseket, IC-feliratokat és X01 helyét dokumentáljuk. A hűtőt az első fotózás kedvéért nem bontjuk le. A rajzon saját P/L/U/X azonosítók szerepelnek mindaddig, amíg a gyári jelölés és vezetősáv-kapcsolat nem igazolt.

A fotók alapján megtervezett mérés minden esetben tartalmazza a körülményeket, a célzott kérdést, a mérési módot, a biztonságos GND-t, az elvárt eredményt és a megállási feltételt. Az új kísérletek csak a hiányzó alkatrész tisztázása után haladhatnak tovább. Ha valamelyik pont csak veszélyesen hozzáférhető, elhalasztjuk. A siker kritériuma a hiba első sérült szakaszának reprodukálható lokalizálása, nem a mindenáron történő bekapcsolás.

**Állapot: tervezett, még nem végrehajtott.** **Forrás:** [mérési protokoll](MEASUREMENT_PROTOCOLS.md), [fotóprotokoll](PHOTO_PROTOCOL.md), [kísérleti sablon](EXPERIMENT_TEMPLATE.md), [bizonyítékregiszter](../EVIDENCE_REGISTER.md).

## 2026-12-20 — HW-007/HW-008: alkatrészjegyzék és korrelációs rekonstrukció

**Előzmény:** A hibás E1 példány korábbi firmware-helyreállítása nem azonos a jelenlegi tápellátási hibával. Az X01 hely eredeti alkatrésze, a donor értéke és a történeti ellentmondások nem tisztázottak. **Kérdés:** a fotóalapú adatbázis és az AMD/Fujitsu referenciaanyagok mennyire szűkítik a lehetséges kapcsolásokat? **Módszer:** [HW-007 alkatrészjegyzék](../research/HW-007/D3313-HW-007-alkatreszjegyzek.md) 61 rekordja, az S6 közös SoC-modellje, 25 lapos Gizmo 2 és 16 lapos APU2c referencia, BKDG, GitHub kód és többnyelvű keresés. **Eredmény:** SCH5627-NS felirat, Q1/Q3 és C1 további explicit bizonyítékként; [HW-008](../research/HW-008/D3313-HW-008-correlation-research.md) 24 jelölt kapcsolatot, alternatív topológiákat, mennyiségi érzékenységi számításokat és kizárási feltételeket ad. **Korlát:** az E1-ről nem találtunk teljes rajzot vagy belső rétegrendet; nem ismert tényleges induktivitás, kapcsolási frekvencia, hálózat, sorrend. Kínai/orosz/spanyol és GitHub keresés negatív eredményei is naplózva. **Döntés:** semmilyen táp alá helyezés nem engedhető; először a dokumentáció, a feliratok és az X01 azonosítása. **Forrás:** HW-008 R01–R14; E19–E24. Működő FUTRO és PET-AI-NEXTGEN érintetlen.

## 2026-12-20 — HW-009–011: virtuális rekonstrukció és gyártói archívum

**Előzmény:** az X01 funkciója és értéke ismeretlen. **Módszer:** [HW-009](../research/HW-009/D3313-HW-009-virtual-reconstruction.md) hat fotóazonos pont és külön ellenőrző pont; 44 induktor- és 14 MOSFET-számítás; [HW-010](../research/HW-010/D3313-HW-010-constraint-reconstruction.md) idealizált konverter és kapacitív modellek, PRISM és más rekonstrukciós tanulmányok; [HW-011](../research/HW-011/D3313-HW-011-oem-archive-research.md) hivatalos Kontron és Fujitsu források, orosz, kínai, spanyol, német és GitHub keresés. **Eredmény:** X01 helyazonosság 7,66 px ellenőrző maradékhibával; a Kontron S6 EOL dokumentuma 2020-08-14, E1x gyártói rekordok és harmadik fél E1 diagnosztikai dokumentuma. **Korlát:** nincs E1 netlist, belső rétegkép vagy biztos X01 alkatrészazonosítás; a Kontron archív PDF helye indexelt, tartalma nem letöltéssel igazolt. **Döntés:** bizonyítékgráf, feltételes számítások és célzott archív kutatás; táp alá helyezés, forrasztás, működő FUTRO teszt tilos. **Bizonyíték:** E25–E31.

## 2026-12-20 — HW-012: differenciáldiagnózis

[HW-012](../research/HW-012/D3313-HW-012-analytical-diagnosis.md) a 61 alkatrészrekord/24 jelölt kapcsolat, fotókorreláció, gyártói és külföldi javítási esetek szintézise. 671 feltételes számítás, négy anchor PASS és 11 külön szerep/hiba jelölt. A bemeneti MLCC csak akkor első szerepjelölt, ha az archív A/B az X01-re és a VIN/GND-re igazolható. A 100 Ω és 0,01–0,02 Ω/OL közötti eltérést nem egyesítjük; eredeti zárlat nem bizonyított. A donor és másodlagos sérülés, downstream védelem külön hipotézis. Nincs konkrét csereérték, fizikai mérés vagy beavatkozás.


## 2026-12-20 · [HW-021](../research/HW-021/D3313-HW-021-BOM.md)

62 rekord, ebből 57 képi hely vagy csoport és 5 nem lokalizált jelölt. A korábbi hiányzó X01 helyén most ismeretlen donor van. Az új 062 (IN) jobb vége és a középtű között 0,3 Ω, B és a középtű között OL (200 Ω). A négy R45 mérés B felől történt. A tekercsek folytonossága, X01 értéke és a hiba oka nyitott. A lap maradjon áramtalanítva.



## [2026-12-20 · HW-023](../research/HW-023/D3313-HW-023.md)

HW-023 · A régi A/B hely az X01 környezetébe esik. Az oldalág és a közös tápút hibája eltérő. A padkárosodás és a hibás alkatrész nem igazolt.

