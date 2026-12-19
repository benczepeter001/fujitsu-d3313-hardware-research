# Measurement protocols / Mérési protokollok

**All tests proposed, none newly performed.** The already faulty D3313-E1 is the only specimen in scope. No work on operating machines, no component harvest, no unverified energized point. This is a staged research protocol rather than an instruction to perform all tests immediately.

| Gate | Objective | Method and pass criteria | Stop criteria |
|---|---|---|---|
| M0 | passive documentation | unpowered, ESD-safe, photograph front/rear where accessible, board revision, markings, DC connector, suspected missing part, coils, BIOS and button/LED region | unsafe access, heatsink removal needed just for first photos, mechanical stress |
| M1 | physical integrity | annotate missing X01 location, visually check damage, confirm part role and restoration need with suitable evidence | missing part not understood, uncertain insulation/backplate, damaged traces; no power |
| M2 | adapter independent check | compatible separate known-good adapter or suitable external load tester; assess loaded voltage under rated specifications, no adapter housing work | abnormal sag/heat, uncertain rating/polarity |
| M3 | map unpowered circuit | disconnect adapter, verify residual energy discharged safely; verify GND and lead resistance, establish endpoints of components against photo, record units/range and both polarities if suitable | unverified ground/net, residual power, ambiguous reading |
| M4 | controlled powered observation | only after M1–M3 pass, cooling intact and appropriate current protection; monitor input and consumption, external USB tester, confirmed safe SPI supply/rails | current limit, unexpected heat/smell, overvoltage, unstable circuit; remove power promptly |
| M5 | sequence investigation | verify actual candidate IC; use safe connected test locations; monitor EN/PGOOD/rails/reset/SPI at suitable temporal resolution | unsafe pin access, unclear signal reference; no casual live probing |
| M6 | repair decision | document evidence connecting fault to component, correct part and compatible rating, review repair risk, then verification | no causal evidence; do not guess or reflow |

## Measurement entry template

ID, timestamp + timezone, board revision, photo ID / point label, exact GND, power state, instrument/model/range, method, expected value and rationale, observed value with units and time behavior, uncertainty, result, inference, stop condition and next measurement. Store raw unedited data privately, sanitized record here.

## Magyar műhelyrend

Az első alkalom kizárólag fényképezés. A működő gépekhez nem nyúlunk. Az X01 eltávolított alkatrész helyén előbb azonosítani kell a két padot és a hozzájuk tartozó áramköri részt; a 19 V körüli régi érték nem elegendő alkatrészválasztáshoz. A mérőcsúcs elcsúszása kárt tehet a panelben: ne mérjünk QFN lábakon kézi élő csúccsal. Árammérőt nem kapcsolunk párhuzamosan a tápra; nem nyitunk hálózati tápegységet. Rögtön leállítjuk a vizsgálatot rendellenes melegedésnél, füstnél, szagnál vagy túláramnál. Tilos a vak feszültséginjektálás, áthidalás, hűtés nélküli indítás és reflow.
