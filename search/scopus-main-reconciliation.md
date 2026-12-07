# Scopus main search, 17 June 2026

The search log records **288 results**. The preserved CSV contains 288 distinct Scopus records, and the BibTeX file contains 314. They share 284 Scopus identifiers (EIDs). Four occur only in the CSV and 30 only in BibTeX, giving **318 distinct records** across the two files. Both files entered deduplication and screening. Of the 98 reports in the review, 19 have a record in this main search. All 19 occur in both formats. [Search log](search-log.csv) · [Export manifest](export-manifest.csv) · [Record-level reconciliation](scopus-main-eids.csv)

## What happened to the records

| Final disposition | Both files | CSV only | BibTeX only |
|---|---:|---:|---:|
| Excluded at screening | 226 | 4 | 25 |
| Full text sought but not retrieved | 2 | 0 | 2 |
| Excluded after full-text assessment | 37 | 0 | 3 |
| Included in the review | 19 | 0 | 0 |
| **Distinct EIDs** | **284** | **4** | **30** |

The three full-text exclusions unique to BibTeX were R004340 (single modality), R004261 (unclear contribution of the additional measurement), and R004460 (outside the final publication window). For R004477 and R004555, the reports were sought and their eligibility remains undetermined because the full text was unavailable. Thus the two exports give the same *observed* included reports under the archived screening decisions. [Screening records](../screening/records.csv) · [Full-text dispositions](../screening/full-text.csv) · [Included reports](../reports/included.csv)

The companion CSV gives one row per EID. It matches the EID in the original CSV to the native identifier in each BibTeX entry's Scopus publication URL. Each row gives the format-specific import IDs, the representative record used for screening, and its final outcome. The 284 shared records agree on title and representative ID. Of those, 281 also agree on a nonempty DOI and three lack a DOI in both files. All 34 records found in only one format have a DOI. Format membership refers to the two **main-search files**. Other database searches could also retrieve the same report. [Record-level reconciliation](scopus-main-eids.csv) · [Import-to-representative mapping](../deduplication/import-map.csv)

## What the June records establish

The search worksheet last saved on 17 June contains the same main query as the search log, including all four blocks for physiological signals, AI or fusion, wearable robotics, and human–robot cooperation or control. The query searches titles, abstracts and keywords and specifies English and publication years 2010–2026. The log also lists four subject areas (engineering, computer science, neuroscience and medicine), three document types (article, conference paper and review), and an exclusion for book chapters and book series. It gives one main-search count. The surviving material does not identify which interface field implemented the book exclusion or the result selection used for each download. [Archived query and filter notes](queries.md)

Contemporaneous project notes describe a preliminary four-block search reported to yield 444 results, followed by revisions to the exclusion terms. An earlier draft of the exclusion block used `W/5` in 64 places and `W/3` in three. The logged block contains six `W/5` and 61 `W/3` operators. Exactly 58 operators changed from `W/5` to `W/3`. All other query tokens in that block match. The three pairs retaining `W/3` throughout were *circuit*, *electrical* and *modular*, each paired with *design*. This identifies the earlier draft precisely. No surviving session record assigns that draft to the 314-item export. With fixed database contents, other criteria and complete exports, widening a proximity window inside this exclusion could only remove records. This change alone cannot produce records unique to **each** file. [Logged exclusion block](queries.md)

The document types also help test a possible difference in book-series filtering. BibTeX contains 21 conference papers, seven articles and two reviews absent from the CSV. Twelve of these 30 are conference papers in Springer proceedings series with DOIs beginning `10.1007/978`. None of those series appears in the main CSV. Removing those 12 from BibTeX would leave 18 BibTeX-only records and all four CSV-only records. The latter comprise three articles and one review. These data identify a difference in source coverage. They do not establish which filters, selections or export actions produced either file. [Record-level reconciliation](scopus-main-eids.csv)

## Replay of the original import

On 18 June 2026 the project import log recorded 288 rows from the main CSV and 314 from BibTeX. Replaying the original `01_merge_normalize_records.py` with copies of the 21 preserved exports and original search log reproduced the archived 8,852-row merged file byte for byte (SHA-256 `9566e4c44c72965964dd0b7836c85b48f019512b54df6354c2bc010a2ceaaac1`). The 17-row export-completeness table also matched byte for byte (`cc6fc38f4e950b2a6d56dee4f761f01cf142d19436582e4b62b96ebd35e122dc`). The script imports both formats, then checks the 17 CSV files against the search log. Its 288/288 check therefore verifies the **main CSV**. The two files already differed before the project imported or deduplicated them. A separate replay of the archived deduplication code using RapidFuzz 3.14.3 reproduced all five archived CSV outputs byte for byte, including the 4,855 records before author adjudication. With the same inputs, the standard-library fallback instead merged two different FMG publications (R002273 and R002275) and yielded 4,854. The original software version is unknown. The final ledger treats both reports separately and records 4,859 screened records after all author decisions. [Export hashes and per-file counts](export-manifest.csv) · [All imported rows](../deduplication/import-map.csv)

| Scopus stream | CSV rows | BibTeX rows | Shared EIDs | CSV-only EIDs | BibTeX-only EIDs |
|---|---:|---:|---:|---:|---:|
| Main | 288 | 314 | 284 | 4 | 30 |
| S1 | 1,080 | 1,079 | 1,077 | 2 | 1 |
| S2 | 172 | 172 | 172 | 0 | 0 |
| S3 | 754 | 752 | 752 | 2 | 0 |

Each S1 file repeats one EID within that file, yielding 1,079 distinct EIDs in the CSV and 1,078 in BibTeX. The main, S2 and S3 files have no within-file duplicate EIDs. These paired exports and their import histories establish what the review screened. The exact cause of the June main-export difference remains unverified. [Export manifest](export-manifest.csv)

## Live check on 7 December 2026

The main search was repeated in the Scopus Documents interface through the University of Twente's institutional subscription. The 6,753-character query was copied from the original log. With the earlier index unavailable, this check tested whether the current database could recover the June records. It did not supply reports for screening. The table shows the total after each step and how many identifiers from each historical file remained. The shared records contribute to both file columns. [Archived syntax](queries.md) · [Identifier-level results](scopus-main-replay-2026-12-07.csv)

| Query and filters on 7 December | Current results | Of the 288 June CSV records | Of the 314 June BibTeX records |
|---|---:|---:|---:|
| Logged query, including the exclusion block, English and publication years 2010–2026 | 375 | 288 | 296 |
| Limit to engineering, computer science, medicine or neuroscience | 358 | 288 | 296 |
| Also limit to articles, conference papers or reviews | 337 | 288 | 296 |
| Also exclude the source type *Book series* | **325** | **288** | **284** |
| With all filters above, substitute the earlier 58 proximity operators inside the exclusion block | 323 | 287 | 283 |

Scopus represented the subject areas by `ENGI`, `COMP`, `MEDI` and `NEUR`, the document types by `ar`, `cp` and `re`, and the excluded source type by `k`. The three allowed document types also exclude book chapters. The 325 records contain all 288 historical CSV EIDs and 37 others. This is a comparison across dates. It does not establish the indexing or publication dates of the 37 additional matches.

Of the 30 EIDs found only in the June BibTeX export, 12 returned when the book-series restriction was lifted. The other 18 were all retrievable by EID. All 18 also matched the four positive concept blocks, the original year limits and English. Adding the logged `AND NOT TITLE-ABS-KEY(...)` clause to that targeted query reduced 18 to zero. This identifies the effect of the exclusion terms on these records in the current index. The earlier proximity settings yielded a strict subset of the 325, removing EIDs `2-s2.0-105048346561` and `2-s2.0-85203664026`. They cannot account for the differences in both directions. [Identifier-level results](scopus-main-replay-2026-12-07.csv)

The final logged conditions are therefore consistent with the coverage of the June CSV. The BibTeX-only records are consistent with broader source coverage or different exclusions at download. No preserved Scopus session identifies the settings or selected rows for that download, or explains the omission of the four CSV-only records. The review retains 288 as the single logged June hit count and 314 as the BibTeX import count.

The replay CSV includes every identifier observed in the two historical files or the 375 current results. A value of 1 means the record was present and 0 means it was absent in that column's defined result set. The last three columns refer to the 18-record targeted check only. Blank cells in those columns mean the record was outside that check.
