# Fujitsu D3313-E1 – független hardverkutatás

**FUTRO S930 / AMD GX-424CC – alaplapi hibafeltárás és helyreállítási napló.**
Állapot: kutatási alapverzió, az elektromos hiba helye még nem bizonyított. Dátum: 2026. december 19.

[English](README.md) | [Kutatási állapot](RESEARCH_STATE.md) | [Bizonyítékok](EVIDENCE_REGISTER.md) | [Alkatrésztérkép](COMPONENT_MAP.md).

## Miért indult a projekt?

A vizsgált FUTRO S930 a processzor és a hűtőrögzítés körüli munka után vált indíthatatlanná. A firmware helyreállítása egy korábbi szakaszban visszahozta a POST-ot, és külön kutatással sikerült visszaállítani a gép eredeti Ethernet-identitását. A későbbi elektromos működési zavar azonban továbbra is nyitott. Nem szeretnénk egy újabb alkatrészt találomra kiforrasztani vagy egy működő gépet szétbontani összehasonlítás céljából.

A [korábbi BIOS-kutatás](https://github.com/benczepeter001/fujitsu-d3313-bios-recovery) változatlanul önálló projekt. A jelen vizsgálat annak eredményeire épít, nem ismétli meg indokolatlanul.

## Olvasási útmutató

- [Magyar helyreállítási napló](docs/RESEARCH_JOURNAL.hu.md): önállóan érthető fejezetek, az októberi és novemberi hibakeresés, a sikerek és zsákutcák.
- [English restoration journal](docs/RESEARCH_JOURNAL.en.md): angol nyelvű változat.
- [Tápellátási térkép](docs/POWER_RAIL_MAP.md): funkcionális, hipotetikus térkép, nem kapcsolási rajz.
- [Mérési protokoll](docs/MEASUREMENT_PROTOCOLS.md): fényképes azonosítás, mérések és megállási feltételek.
- [Dokumentációs szabvány](DOCUMENTATION_STANDARD.md), [forrásjegyzék](SOURCES.md), [változásnapló](CHANGELOG.md), [hozzájárulás](CONTRIBUTING.md).

## Felhívás

Üdvözlünk minden ellenőrizhető, típusspecifikus észrevételt: pontos PCB-revízióval ellátott alkatrészfotót, korábbi javítási esetet, igazolt tápágat, gyártói dokumentációra mutató jogszerű hivatkozást. A működő FUTRO gépeket nem használjuk kísérleti eszközként. Az új kutatás kizárólag a meghibásodott példánnyal foglalkozik. Nyers személyre szabott firmware, sorozatszám, MAC és hitelesítő adat nem publikálható.

Az [első kutatási jelentés archivált változata](archive/2026-12-19_initial_diagnostic_report.hu.md) megőrzi a december 19-i eredeti kiindulási állapotot. Az új kutatási anyag licencéről a tulajdonos külön dönt; a régi BIOS-projekt licencét nem módosítjuk.
