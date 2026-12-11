# Reconciled study selection and original screening decisions

The database search took place on 17 June 2026. This page reconstructs the recorded screening decisions. The publication windows were revised during screening to reduce the predominance of hand-only work. The figures below describe the corpus obtained under that decision. The original two-branch flow below is retained so that the later reassessment can be followed by record ID.

## Reconciled flow for Fig. 1(b)

The figure reports final decisions by database publication year. Of 4,859 records screened, 1,619 fell in 2023–2026. The exclusion of 556 outside scope and 150 after anatomical review left 913 upper-limb records. Of these, 368 were excluded (189 explicit exoskeleton applications, 101 clinical or outcome assessments, 26 indirect or non-motion methods, one retraction and 51 from the former sensor category). The 51 comprise 47 exclusions on reassessment and four technically eligible hand-only reports outside the publication window. The ten eligible sensor records had targeted full-text checks and are included in the 2024–2026 column (five in 2025 and five in 2026).

| Stage | 2024–2026 | 2023 | Both |
| --- | ---: | ---: | ---: |
| Records retained after screening the 913 | 401 | 144 | 545 |
| Excluded before retrieval within these branches | 20 | 123 | 143 |
| Reports sought | 381 | 21 | 402 |
| Full texts unavailable | 9 | 0 | 9 |
| Reports assessed | 372 | 21 | 393 |
| Reports carried into final eligibility assessment | 126 | 17 | 143 |
| Excluded at final eligibility assessment | 42 | 4 | 46 |
| Database reports included | 84 | 13 | 97 |

From the 372 assessed in 2024–2026, 174 used a single modality, 13 used the additional source only for validation and eight had an unclear contribution. This left 177 multisource candidates. Removing 51 hand-only reports from 2024 left 126 for final assessment. In 2023, 13 reports entered the inventory directly and four of eight targeted checks yielded further entries. Three hand-only reports and one validation-only report were excluded at this step. Final assessment excluded 39 reports on scope (35 and four, respectively) and seven later-branch reports with an unclear contribution. One of three author-identified reports qualified, bringing the total to 98.

The 296 full-text exclusions comprise 174 single-modality, 14 validation-only, 15 unclear-contribution, 54 publication-window and 39 other scope exclusions. The four sensor records excluded on publication year are already among the 368 earlier exclusions. Each database report occupies one route in these reconciled counts. The original retrieval ledger accounts for 392 records sought, and the ten additional eligible IDs are traceable in the [reassessment ledger](sensor-reassessment.csv) and [source evidence](../reports/reassessment-evidence.csv). Other targeted checks supporting earlier screening exclusions remain documented in the reassessment ledger. The [flow file](flow.csv) identifies the current figures with the phase `reconciled Fig. 1(b)`; earlier phases preserve the decisions in their original order.

## Explicit exoskeleton applications

Of the 913 upper-limb records, 189 were excluded under the screening category `explicit exoskeleton application`. The [screening ledger](records.csv) lists these records under `reason_or_final_outcome`. The code records the application named as the reason for exclusion. The type of testing varied across records.

For example, [R000006](https://doi.org/10.1109/LRA.2023.3330678) tested shared control of a worn upper-limb exoskeleton. [R000215](https://doi.org/10.1109/BioRob60516.2024.10719824) measured muscle activity and grip force in six healthy workers and described active control of an industrial wrist exoskeleton as future work. On 8 December 2026 the authors confirmed that R000215 retains its original exclusion under this code.

The [included inventory](../reports/included.csv) provides contrasting device examples. [R003018](https://doi.org/10.1109/TNSRE.2025.3549376) supported the forearm at the robot's end effector (Section II-B, Fig. 1), and [R004697](https://doi.org/10.1016/j.mechatronics.2025.103450) used a two-degree-of-freedom end-effector robot with a forearm support (Section 2.1, Fig. 1a). Both were included as rehabilitation robot studies. [R004723](https://doi.org/10.1007/s00521-024-10001-y) was retained as a control simulation. These cases document the recorded decisions. The historical ledger provides no finer device-level rule for all 189 exclusions.

## What happened to the 144 records from 2023?

In the original screening, the 535 records comprised 144 from 2023 and 391 from 2024–2026. Excluding 20 reviews from the latter branch left 371 original reports for retrieval. All 144 records from 2023 were reconsidered. At the title/abstract step, 123 were excluded. Of these, 101 were coded as hand/wrist-only and outside the revised window, seven did not show an additional modality, eight were outside the original scope, and seven were reviews. Thirteen went directly into the working inventory for later full-text assessment. Eight uncertain cases received a targeted full-text check. All 21 full texts were obtained.

| Route among the 21 full texts | Entered the working inventory | Excluded before entering the inventory | Included after inventory reassessment | Excluded at inventory reassessment |
| --- | ---: | ---: | ---: | ---: |
| Directly retained on the abstract (13) | 13 | 0 | 10 | 3 |
| Targeted full-text check (8) | 4 | 4 | 3 | 1 |
| Total | 17 | 4 | 13 | 4 |

The four excluded **before** entering the inventory were R001964, R004460 and R006038 (hand/wrist-only, outside the time window), and R002323 (the optical reference was used only to validate inertial estimates). The four excluded **after** entering the inventory were R002097, R002906, R002922 and R003624. These have working-inventory IDs and are part of the 39 scope exclusions. The 13 retained at the abstract step and the 13 finally included are different sets.

The [144-record ledger](records-2023.csv) links these stages by record ID. The abstract decision is provisional. The historical label `Unclear — not included` marks the eight cases sent for a full-text check. It is not their final disposition. The two reason columns ending in `_zh` retain the wording of the original working notes. Page locators are provided where a full text was checked. Blank cells mean the step did not apply or the field was not recorded. Titles and final outcomes can be retrieved by ID in [screened records](records.csv) and [full texts](full-text.csv).

## What do the exclusions in the original two branches count?

Each report had one disposition at the step when it was excluded. The table records the original screening and retrieval decisions.

| Database reports | 2024–2026 branch | 2023 branch | Both branches |
| --- | ---: | ---: | ---: |
| Full texts sought | 371 | 21 | 392 |
| Not retrieved | 9 | 0 | 9 |
| Assessed | 362 | 21 | 383 |
| Single modality at initial full-text assessment | 174 | 0 | 174 |
| Additional source used only for validation | 13 | 1 | 14 |
| Insufficient information about the additional source | 15 | 0 | 15 |
| Outside the final time windows | 51 | 3 | 54 |
| Outside scope on working-inventory reassessment | 35 | 4 | 39 |
| Total excluded after assessment | 288 | 8 | 296 |
| Included from database searches | 74 | 13 | 87 |

The 51 were hand-only reports from 2024. The three were hand/wrist-only reports from 2023. The 101 hand/wrist-only records excluded on the 2023 abstracts are already counted among the 4,467 exclusions before full-text retrieval. Of the 15 reports with insufficient information, eight were classified at initial full-text assessment and seven at working-inventory reassessment. The nine unavailable reports never reached full-text assessment.

The 133-report working inventory comprised 116 reports from the later branch (167 candidates minus 51 window exclusions) and 17 restored from 2023. Reassessment excluded 39 on scope and seven for insufficient information. The [39 scope decisions](inventory-scope-exclusions.csv) identify each report, its original candidate status and the recorded reason for its final exclusion. For example, R002464 had one decoder input and angle targets from a second device. The latter supplied the training outcome. In R002323 the optical system provided a validation reference. Neither use satisfies the additional-information criterion. They appear in different rows because the decisions were made at different steps.

The separate assessment of the authors’ three previous reports yielded one inclusion. The original synthesis therefore comprised 87 database-derived reports and one author-identified report.

## Author-recommended reports

The author recalls recommending the three reports listed as [inventory IDs 134–136 in the full-text ledger](full-text.csv) on **10 November 2026**. No contemporaneous record of the recommendation date is available. Report 134 was included. Reports 135 and 136 were assessed for context and excluded from the synthesis.

## Sensor-category reassessment

Commercially available and custom-built sensors were eligible under the revised criteria. The authors revisited 61 original screening exclusions filed under the combined sensor category. All 61 had distinct database record IDs. None had previously appeared in the 392-record database retrieval branch or the original 88-report inventory. An additional five-line priority form covered five of the same records.

| What the author entered on the 61-record form | Records | Outcome under the published windows |
| --- | ---: | --- |
| Include | 14 | Ten entered the main synthesis. Four hand-only reports from 2023–2024 are documented separately. |
| Exclude | 45 | The form recorded the decisions. The later author clarification supplies their reasons. |
| Decision field blank | 2 | See the individual entries for R002926, R003515. |

Four additional papers marked for inclusion studied hand/wrist tasks in 2023 or 2024 and fell outside the hand-only publication window. Their records and the evidence for the anatomical assignment are retained in the reassessment table. Two decision fields on the original form (R002926, R003515) were blank. The subsequent author decisions and their grounds are recorded separately. The [61-row ledger](sensor-reassessment.csv) separates the author’s entry from the publication-window check, its evidence and the final outcome. It retains the five priority-form notes and date strings exactly where entered. The prepared material recorded targeted full-text checks for 11 items and checks of historical records for the other 50. Additional full-text checks of the four early candidates established their hand/wrist targets. The available documentation does not support a count of 61 newly retrieved full texts.

On 7 December 2026 the author clarified the 45 exclusions. A single-modality rule covers 40 records labelled single-modal and two labelled single-modal comparisons. In the latter two, the original coding identified no combined contribution to a tested method. Three records received individual explanations. The columns `historical_modality_coding`, `author_clarification_date`, `author_clarification_basis` and `author_clarification_of_exclusion` preserve the basis and date of those reasons. A separate `source_check_for_clarification` column gives source locations for the three individual explanations and the two comparisons. Repeated entries for the group rule represent one author clarification applied to the original coding. The phrase “individual revised reason unrecorded” in `records.csv` describes what was recorded before this clarification.

One of the three, R001986, tested a prosthetic hand using myoelectric commands, tactile reflexes and haptic feedback. The author distinguished this task from movement-intention prediction. The review also accepts measured contributions to control and feedback. The paper's 2023 publication year places it outside the 2025–2026 hand/wrist window. Its original exclusion stays among the 45. The four window exclusions in the flow refer to records originally marked for inclusion.

The original 4,859 records partition into 392 reports sought in the original database branches, 61 historical screening exclusions later reopened, and 4,406 original screening exclusions outside this reassessment. The final synthesis contains 87 originally included database reports, 10 further database reports and one report identified from the authors’ previous research (98 total). The 54 original full-text window exclusions comprised 51 later-branch and three earlier-branch records. The four newly assessed out-of-window records arose from the separate 61-record reassessment. The [flow file](flow.csv) labels both the original and updated totals by phase.

Studies reporting similar devices or participants retain distinct publication IDs. The [evidence table](../reports/reassessment-evidence.csv) documents known or possible participant overlap, the task, comparator and limits of each newly included report. Report counts describe publications and cannot establish the number of independent cohorts.

## Which reports contribute to the anatomical comparison?

The final groups reflect the target or system task. Hand/wrist-only reports address hand or isolated wrist movement or function. Arm reports address arm or proximal-joint movement or control. Mixed reports involve arm and hand/wrist targets or linked commands within one task. Contextual reports address a broader assistive-system task, such as selecting an object for an external robot or issuing a navigation command. The location of an electrode alone does not determine the group. Examples by working-inventory ID include 25 (arm raise, elbow flexion and fist closure) and 108 (object selection and retrieval by an external assistive arm).

The [updated inventory](../reports/included.csv) identifies 31 arm, 54 hand/wrist, 9 mixed arm–hand and 4 contextual reports. The original four contextual reports were from the 2024–2026 branch. Two dated 2024 (inventory IDs 108 and 109) remained eligible because the restriction in that branch applied to hand-only reports. The common 2025–2026 window retains 17 arm, 54 hand/wrist, 3 mixed arm–hand and 2 contextual reports (76 in total). The direct arm versus hand comparison uses 17 and 54 as its denominators. Applying the same years to included reports cannot recover studies missed by the original search or screening.

## Publication year used for screening

For database reports, eligibility and the common 2025–2026 analysis use the publication year of the database record retained at deduplication. The retained ID can be traced to its original export in the [import map](../deduplication/import-map.csv). If duplicate exports supplied different years, the retained record supplied the year. A retrospective check matched all 4,859 screened records to their retained export years and all 97 database-derived inclusions to the screening ledger. Eighteen duplicate groups had different export years; none contributed a report to the final synthesis. The one author-identified inclusion was published online and assigned to a journal issue in 2025.

The table gives the two cases raised in review and four further examples. Online publication and issue assignment are separate events. The last column explains the effect of using the online year for that individual report. This comparison does not reconstruct the corpus that a new search using first-online dates would retrieve.

| Retained record / inventory | Database export and screening year | First online | Journal issue or volume | Effect on this report |
|---|---|---|---|---|
| [R002273 / 141](https://doi.org/10.1109/TMECH.2024.3386929), hand/wrist | IEEE Xplore Q23, 2025 | 26 Apr 2024 | Feb 2025, vol. 30(1) | Included under the recorded year. The online year falls before the hand-only cutoff. |
| [R003075 / 120](https://www.mdpi.com/1424-8220/24/1/70), mixed arm–hand | PubMed main (also S2), 2023 | 22 Dec 2023 | Jan 2024, vol. 24(1) | Both years qualify for the extended window. Neither qualifies for the common window. The bibliography cites the 2024 issue. |
| [R002028 / 39](https://doi.org/10.1109/TFUZZ.2024.3438805), hand/wrist | IEEE Xplore Q23, 2025 | 6 Aug 2024 | Aug 2025, vol. 33(8) | Included under the recorded year. The online year falls before the hand-only cutoff. |
| [R005937 / 102](https://doi.org/10.1016/j.bspc.2024.107223), hand/wrist | Scopus S1, 2025 | 23 Nov 2024 | Mar 2025, vol. 101 | Included under the recorded year. The online year falls before the hand-only cutoff. |
| [R004757 / 98](https://doi.org/10.1109/TASE.2024.3415650), arm | Scopus main, 2025 | [24 Jun 2024](https://repository.essex.ac.uk/38646/) | 2025, vol. 22 | Both years qualify for the extended window. Only the recorded year qualifies for the common window. |
| [R002013 / 121](https://doi.org/10.1109/TFUZZ.2022.3198172), mixed arm–hand | IEEE Xplore Q23, 2023 | 11 Aug 2022 | Apr 2023, vol. 31(4) | Included in the extended window under the recorded year. The online year falls before its 2023 cutoff. Neither year qualifies for the common window. |
