# Grafted, Not Replaced – conventions

First **thematic series** (series.yml `kind: thematic`): no single Bible book. See PLAYBOOK.md section 13.
Source: Hannes's paper "Grafted, Not Replaced" / "Eingepfropft, nicht ersetzt" (not a set of Google Docs).

## Refs
Every ref names its book with the OSIS code: `Acts 2:1-2:13`; several passages with `;`:
`Gen 12:1-12:3; Isa 49:6-49:6`. Book names per language come from build/books.py.
Bible file: one `# <Name> {<OSIS>}` heading per book, then `## Hoofstuk/Kapitel/Chapter n` as usual.
Old Testament verse numbers follow the Hebrew text (checked against WLC).

## Day plan
| Day | ref | Source |
|---|---|---|
| 01 | Jer 31:31-31:34 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 02 | Gen 12:1-12:3; Isa 49:6-49:6 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 03 | Ezek 36:24-36:28 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 04 | Acts 2:1-2:13 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 05 | Acts 2:36-2:47 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 06 | Acts 8:4-8:17 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 07 | Acts 10:1-10:33 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 08 | Acts 10:44-11:18 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 09 | Acts 15:1-15:21 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 10 | Acts 21:17-21:26 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 11 | Acts 26:12-26:20 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 12 | Gal 3:6-3:18 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 13 | Gal 3:19-3:29 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 14 | Rom 11:1-11:10 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 15 | Rom 11:11-11:24 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 16 | Rom 11:25-11:36 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 17 | Eph 2:11-2:22 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 18 | Eph 3:1-3:6; Rom 14:1-14:12 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 19 | Acts 28:16-28:31 | Hannes's paper “Grafted, Not Replaced” (EN/DE, uploaded 2026-12-05) |
| 20 | Matt 3:7-3:10; Rom 9:1-9:5; Rom 10:1-10:4 | Hannes's request 2026-12-20: how we look at Israel today |

## Further study (after day 19, not a numbered day)
"Vir verdere studie / Zur Vertiefung / For further study": dispensationalism (fair presentation, four points),
the origin of the two-peoples doctrine (Darby, Scofield Reference Bible, 1967 revision, German edition 1972),
Scofield the man (documented facts only, with Hannes's caveat), the later parting of the ways; bibliography.
Rabbinic Judaism (paper XI.E) is left out.

## Headings (exactly)
The third heading is "Insigte uit die Hebreeus" (OT days) or "Insigte uit die Grieks" (NT days).
| | AF | DE | EN |
|---|---|---|---|
| H2 | Dieper Delf: Konteks en Betekenis | Tiefer graben: Zusammenhang und Bedeutung | Digging Deeper: Context and Meaning |
| H3 | Historiese, Kulturele en Literêre Konteks | Geschichtlicher, kultureller und literarischer Hintergrund | Historical, Cultural and Literary Background |
| H3 | Insigte uit die Hebreeus / Grieks | Einsichten aus dem Hebräischen / Griechischen | Insights from the Hebrew / Greek |
| H3 | Teologiese Kernwaarhede | Zentrale theologische Wahrheiten | Core Theological Truths |
| H2 | Praktiese Toepassing | Für das Leben heute | Living It Out |
| H3 | Vrae vir Selfondersoek | Fragen zur persönlichen Besinnung | Questions for Personal Reflection |
| H2 | Gebed | Gebet | Prayer |

Raw downloads (`*-raw.*`) are not kept for this series (8 whole books, ~7 MB); `python3 build/fetch_source.py <OSIS> grafted` recreates them. The `*-source.txt` files are what the checks use.
