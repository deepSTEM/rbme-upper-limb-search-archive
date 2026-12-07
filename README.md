# Search and selection archive for the RBME upper-limb review

This archive accompanies *Multi-modal Sensing and Learning for Upper-Limb Robotic Prostheses: A Systematic Review of Fusion Strategies and Real-World Adaptation*. The review asks when an additional source of information improves upper-limb decoding or prosthesis-related function. The three databases were searched on **17 June 2026**. The final synthesis contains **88 reports**.

## Find a query, decision, or report

| Question | File |
| --- | --- |
| What did each database search use, and how many results did it return? | [Readable database-specific queries](search/queries.md) and [original search log](search/search-log.csv) |
| Which exports were imported? | [Export filenames, row counts, and SHA-256 checksums](search/export-manifest.csv) |
| Which rows were merged or removed? | [All 8,852 imports and their representative record IDs](deduplication/import-map.csv) and [11 author adjudications](deduplication/adjudications.csv) |
| What happened to each screened record? | [4,859 screening decisions](screening/records.csv) |
| Which full texts were sought? Why were reports left out? | [392 database reports and three author-identified reports](screening/full-text.csv) |
| How were the 144 records from 2023 rescreened? | [Decision paths, exclusion counts and anatomical groups](screening/selection-notes.md), [144 record-level decisions](screening/records-2023.csv) and [17 restored reports](screening/restored-2023.csv) |
| Which 39 reports left the working inventory on scope? | [Inventory IDs, original candidate status and final exclusion reasons](screening/inventory-scope-exclusions.csv) |
| Which reports were included? | [88 included reports, with DOI, anatomical group, and common-window membership](reports/included.csv) |
| How can the totals be checked? | [Flow counts](screening/flow.csv) and [a verification script using standard Python](verify.py) |

A database record keeps its `R` identifier across the import map, screening ledger and full-text table. A report that entered the 133-report working inventory also has a numeric inventory ID. The three reports from the authors’ previous research have IDs 134–136. The included-report table links the two identifiers. Bibliographic titles are retained as recorded.

## Search and removal of duplicates

The search log records four Scopus streams, five PubMed streams and six IEEE Xplore streams. The sum of their recorded hit counts is 6,434, with overlap between streams. The 17 CSV exports contain 6,535 rows. IEEE Xplore stream Q2 was exported in three parts with 101 overlapping rows. Four additional Scopus BibTeX exports contributed 2,317 rows, bringing the number of imported rows to 8,852.

The archived procedure grouped exact normalized DOI or PMID matches and compared normalized titles in year and title blocks. Title similarity of at least 97 on a 100-point scale qualified for an automatic merge. The procedure flagged scores from 92 through 96 for manual review. The preferred record was selected by metadata completeness, with further tie-breaks for available fields and database priority. The authors reviewed 11 groups with conflicting DOI metadata at the level of the published report. Nine groups contained separate publications. Two groups retained a single representative on the evidence recorded for each pair. Journal and conference reports can describe the same study. Each group in the adjudication table lists its DOI pair, current identifiers and basis for the decision. The archived match-rule column in the import map records the earlier matching step. Use the representative ID and action columns for the current decision.

Reconciliation removed 3,989 duplicate import rows and four non-research records (two front covers and two tables of contents from different proceedings), leaving 4,859 records for screening. Of these, 4,467 were excluded before full-text retrieval. The main Scopus stream has 288 CSV rows and 314 BibTeX rows. The archive does not establish whether the two exports used identical settings. Both file counts and their checksums are retained.

## Screening and full-text selection

The first author screened titles and abstracts. The first and second authors jointly assessed eligibility at full text, and the last author adjudicated disagreements. Automated and AI-assisted tools supported record management and preliminary labeling. All exclusions received human review. Research prototypes using eligible non-invasive modalities were allowed. The authors rechecked all 61 historical entries in the combined sensor category after removing a commercial-availability restriction. All 61 correspond to separate records and were excluded. The authors confirmed separate screening exclusions for R002273 (pressure-based FMG) and R002275 (capacitive FMG). No report-specific eligibility reason was recorded for either. The original category cannot establish a reason under the revised criteria. Report-specific revised reasons were also unavailable for the other 59 records. All 150 records initially flagged for body-region confirmation were reviewed and excluded.

Of 1,619 records dated 2023–2026, 913 concerned upper-limb applications. Removing 189 explicit exoskeleton applications and 189 further screening exclusions left 535. The 2024–2026 branch yielded 371 original reports sought, nine unavailable and 362 assessed. Of these, 167 were initially identified as multisource candidates. During screening, the authors revised the windows to retain arm/mixed work from 2023–2026 and hand-only work from 2025–2026. They removed 51 hand-only reports from 2024 and restored 17 from the previously screened 2023 pool of 144. This produced a working inventory of 133. Final reassessment excluded 39 reports on scope and seven for insufficient information about the additional source, leaving 87 database-derived reports.

The [branch-by-branch reconstruction](screening/selection-notes.md) explains how 144 records from 2023 led to 21 full-text assessments, 17 working-inventory entries and 13 inclusions. Four were excluded before entering the inventory and a different four on its reassessment. Across both branches, 392 reports were sought, nine were unavailable, 383 were assessed and 296 were excluded. Of the 54 full-text window exclusions in Fig. 1(b), 51 came from 2024 and three from 2023. The 39 scope exclusions occurred at working-inventory reassessment. The public ledger gives the report-specific rationale for each.

Three reports identified from the authors’ previous research were assessed using the same criteria. The gaze–muscle fusion study was included. The two activation–deformation studies provided mechanistic context and were excluded from the primary synthesis. Identification dates for these three reports were not recorded. The revision involved no additional database search.

## Interpretation

The final 88 reports comprise 31 arm, 45 hand/wrist, eight mixed and four contextual reports. Restricting this corpus to 2025–2026 retains 66 reports (17 arm, 45 hand/wrist, two mixed, two contextual). This comparison describes the included reports over the same period. The retrospective window change may affect observed modality, task and deployment distributions. The original PubMed human and full-text-availability filters may have missed engineering or incompletely indexed studies. The sensitivity analysis cannot estimate the number missed.

The release contains the recorded query strings, export checksums, bibliographic identifiers and selection decisions. Publisher full texts and bulk abstracts are held outside the public archive. Check the original database log when interpreting interface filters or historical query syntax. The exact historical fuzzy-matching software version is unavailable.

The flow uses the [PRISMA 2020 flow-diagram guidance](https://www.prisma-statement.org/prisma-2020-flow-diagram). To reproduce the ledger counts locally, download this repository and run `python verify.py`.
