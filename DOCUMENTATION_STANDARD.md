# Documentation standard / Dokumentációs szabvány

## Standalone chapters / Önállóan olvasható fejezetek

Every chapter starts by naming the specific D3313-E1 specimen and the problem phase, summarizing the relevant prior evidence before presenting new observations. Do not assume the reader has read chapters in sequence. Write naturally, in complete paragraphs, with a clear chronological arc. Tables supplement the narrative; they do not substitute for an explanation of how a conclusion was reached.

Minden fejezet álljon meg önmagában: nevezze meg az alaplapot, a vizsgált jelenséget, a kapcsolódó előzményeket és az adott vizsgálat célját. A mérési táblázat mellett folyószövegben fejtsük ki, miért történt a vizsgálat és mit zárt ki (vagy mit nem). A szükséges ismétlés szándékos, nem szerkesztési hiba.

## Evidence classes / Bizonyossági osztályok

- OFFICIAL: manufacturer or normative source, scoped to exact model/revision.
- DOCUMENTED-PRIOR: published or preserved prior research record, not a new experiment.
- REPORTED: user report in historical chat; raw logs/photos not re-examined.
- RECOLLECTION: prior assistant summary or later recollection; lower strength, especially where contradictory.
- SECONDARY: third-party catalogue or reported photo metadata; useful lead, independent validation required.
- RELATED: data from a different D3313 variant, not proof for E1.
- INFERRED: engineering inference with explicitly named supporting evidence.
- OPEN: hypothesis not validated.

Use stable E-identifiers from the evidence register. A component datasheet proves characteristics of a part, not installation in a board. A post-recovery success does not prove a later failure has the same cause. When evidence differs, preserve both reports and explain the discrepancy; no silent normalization. Distinguish timestamp of a record from the event timestamp. Never manufacture a reading or exact date.

## Required experiment record / Kötelező naplómezők

- Date/time (time zone), experiment ID, specimen/revision, operator and sources.
- Context, research question, hypothesis and alternatives.
- Relevant theory, instruments (model/range, lead resistance where applicable), setup and power state.
- Exact physical test point identified by approved, annotated photo and electrical verification; reference GND.
- Method, expected values/ranges, explicit stop and rollback conditions; no execution if unsafe.
- Raw values and units, temporal behavior, images/logs and hashes where appropriate.
- Interpretation separating fact from inference, uncertainty, limitations, negative results.
- Conclusion, next test and affected evidence IDs.
- Original records are immutable; corrections append with dates and provenance.

## Bilingual and public release policy

Maintain Hungarian and English narrative in sync; source IDs and units must match. Avoid redistributing firmware, licensed schematics or third-party photos without permission. Remove real MAC/UUID/serial numbers, credentials, private paths, EXIF location, and unrelated infrastructure information. Public-facing measurement evidence must be sanitized without falsifying data; preserve originals privately. Independent contributions identify the exact platform and evidence quality.

## Scope / Hatáskör

Non-destructive work on the faulty specimen only. An absent part or unidentified point is a stop condition, not permission to guess. Operational FUTRO units remain untouched. If an experiment cannot be performed safely, document the reason and defer it.
