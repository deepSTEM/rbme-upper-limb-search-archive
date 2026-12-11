# Search and selection archive for the RBME upper-limb review

This archive accompanies *Multi-modal Sensing and Learning for Upper-Limb Robotic Prostheses: A Systematic Review of Fusion Strategies and Real-World Adaptation*. The review asks when an additional source of information improves upper-limb decoding or prosthesis-related function. The three databases were searched on **17 June 2026**. The final synthesis contains **98 reports**.

## Find a query, decision, or report

| Question | File |
| --- | --- |
| What did each database search use, and how many results did it return? | [Readable database-specific queries](search/queries.md) and [original search log](search/search-log.csv) |
| Why do the main Scopus files have 288 and 314 records? | [Scopus main-search reconciliation](search/scopus-main-reconciliation.md) and [record-level checks against Scopus on 7 December 2026](search/scopus-main-replay-2026-12-07.csv) |
| Which exports were imported? | [Export filenames, row counts, and SHA-256 checksums](search/export-manifest.csv) |
| Which rows were merged or removed? | [All 8,852 imports and their representative record IDs](deduplication/import-map.csv) and [11 author adjudications](deduplication/adjudications.csv) |
| How does Fig. 1(b) reach 98 included reports? | [Reconciled screening flow by year](screening/selection-notes.md#reconciled-flow-for-fig-1b) and [machine-readable counts](screening/flow.csv) |
| What happened to each screened record? | [4,859 records, with original disposition and current outcome](screening/records.csv) |
| Which reports were sought in the original selection? | [392 database reports and three author-identified reports](screening/full-text.csv) |
| How were the 144 records from 2023 rescreened? | [Decision paths, exclusion counts and anatomical groups](screening/selection-notes.md), [144 record-level decisions](screening/records-2023.csv) and [17 restored reports](screening/restored-2023.csv) |
| Which 39 reports left the working inventory on scope? | [Inventory IDs, original candidate status and final exclusion reasons](screening/inventory-scope-exclusions.csv) |
| Which reports were included? | [98 reports, with DOI, anatomical group and date-window membership](reports/included.csv) |
| How did the sensor-category reassessment change eligibility? | [61 author decision records, including the five priority records](screening/sensor-reassessment.csv) and [the revision flow](screening/selection-notes.md#sensor-category-reassessment) |
| How were the newly included reports characterized? | [Report-level outcomes, comparison design and source locations](reports/reassessment-evidence.csv) |
| Which study comparisons, outcomes and validation designs support the synthesis? | [98 report-level extractions](reports/comparative-evidence.csv), [Table III codes](reports/table-iii-codes.csv) and [coding notes](reports/evidence-notes.md) |
| Which examples in Fig. 4 come from excluded candidates? | [Five illustrative examples and their recorded dispositions](reports/figure-4-illustrations.csv) |
| How can the totals be checked? | [Original and revised flow counts](screening/flow.csv) and [a verification script using standard Python](verify.py) |

A database record keeps its `R` identifier across the import map, screening ledger and full-text table. A report that entered the 133-report working inventory also has a numeric inventory ID. The three reports from the authors’ previous research have IDs 134–136. The included-report table links the two identifiers. Bibliographic titles are retained as recorded. Reports first included on the sensor-category reassessment were assigned inventory IDs starting at 137. The full-text table preserves the original two screening branches. Reopened records link to the reassessment table by database record ID. In the screening table, `disposition` and `reason_or_final_outcome` record the original selection and `current_outcome` gives the updated decision.

## Search and removal of duplicates

The search log records four Scopus streams, five PubMed streams and six IEEE Xplore streams. The sum of their recorded hit counts is 6,434, with overlap between streams. The 17 CSV exports contain 6,535 rows. IEEE Xplore stream Q2 was exported in three parts with 101 overlapping rows. Four additional Scopus BibTeX exports contributed 2,317 rows, bringing the number of imported rows to 8,852.

The archived procedure grouped exact normalized DOI or PMID matches and compared normalized titles in year and title blocks. Title similarity of at least 97 on a 100-point scale qualified for an automatic merge. The procedure flagged scores from 92 through 96 for manual review. The preferred record was selected by metadata completeness, with further tie-breaks for available fields and database priority. The authors reviewed 11 groups with conflicting DOI metadata at the level of the published report. Nine groups contained separate publications. Two groups retained a single representative on the evidence recorded for each pair. Journal and conference reports can describe the same study. Each group in the adjudication table lists its DOI pair, current identifiers and basis for the decision. The archived match-rule column in the import map records the earlier matching step. Use the representative ID and action columns for the current decision.

Reconciliation removed 3,989 duplicate import rows and four non-research records (two front covers and two tables of contents from different proceedings), leaving 4,859 records for screening. Of these, 4,467 were initially excluded before full-text retrieval. The main Scopus stream has 288 CSV rows and 314 BibTeX rows. Both files were imported. They share 284 Scopus identifiers, including all 19 reports from this stream that entered the review. A 7 December 2026 check recovered all 288 CSV records under the logged conditions and located where the 30 BibTeX-only records left the results. The exact June settings for each download are unrecorded. [Scopus main-search reconciliation](search/scopus-main-reconciliation.md)

## Screening and full-text selection

The first author screened titles and abstracts. The first and second authors jointly assessed eligibility at full text, and the last author adjudicated disagreements. Automated and AI-assisted tools supported record management and preliminary labeling. All exclusions received human review. Research prototypes using eligible non-invasive modalities were allowed. All 150 records initially flagged for body-region confirmation were reviewed and excluded. The current flow applies the final eligibility decisions at each screening step.

Of the 4,859 records screened, 1,619 dated from 2023–2026. After 556 outside-scope exclusions and 150 exclusions following anatomical review, 913 upper-limb records remained. Screening excluded 368 (189 explicit exoskeleton applications, 101 clinical or outcome assessments, 26 indirect or non-motion methods, one retraction and 51 from the former sensor category). This left **545 records**.

The 2024–2026 branch had 401 records and yielded 84 database reports. The 2023 branch had 144 records and yielded 13. Together they account for **97 database reports**. Of [three reports recommended by the author](screening/selection-notes.md#author-recommended-reports), the gaze–muscle fusion study qualified, bringing the total to **98**. The two activation–deformation studies provided mechanistic context.

The [reconciled flow by year](screening/selection-notes.md#reconciled-flow-for-fig-1b) gives the retrieval, assessment and exclusion counts. It includes the ten eligible sensor-reassessment records in their publication-year branch. The [61 reassessment decisions](screening/sensor-reassessment.csv), the [original retrieval ledger](screening/full-text.csv) and the [original 2023 branch](screening/records-2023.csv) document when and why each decision was made. No additional database search was performed.

## Interpretation

The updated 98 reports comprise 31 arm, 54 hand/wrist, 9 mixed arm–hand and 4 contextual reports. Restricting this corpus to 2025–2026 retains 76 reports (17 arm, 54 hand/wrist, 3 mixed arm–hand and 2 contextual). The direct arm versus hand comparison uses 17 and 54 reports. The retrospective window change may affect observed modality, task and deployment distributions. The original PubMed human and full-text-availability filters may have missed engineering or incompletely indexed studies. The sensitivity analysis cannot estimate the number missed.

The release contains the recorded query strings, export checksums, bibliographic identifiers and selection decisions. Publisher full texts and bulk abstracts are held outside the public archive. Check the original database log when interpreting interface filters or historical query syntax. The exact historical fuzzy-matching software version is unavailable.

The flow uses the [PRISMA 2020 flow-diagram guidance](https://www.prisma-statement.org/prisma-2020-flow-diagram). To reproduce the ledger counts locally, download this repository and run `python verify.py`.
