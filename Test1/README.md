# Test1 - PubMed search and title/abstract screen, protocol v0.1

Run 2026-11-30, PubMed via NCBI E-utilities. The query is Appendix A.3 of `protocol/NAM_WG_scoping_review_OSF_draft1.docx`, rebuilt from the protocol text and verified to return the same count. **3,118 records retrieved; 12/13 seed studies found (92.3%, above the 90% target in item 22).**

## Files
| File | Rows | What it is |
|---|---|---|
| `1_include.csv` | 1,490 | Passed title/abstract screening - go to full text |
| `2_excluded.csv` | 1,628 | Excluded, one reason each in `exclusion_reason` |
| `3_human_review.csv` | 0 | Empty - all records resolved. Header kept for future rounds |
| `4_final.csv` | 1,490 | Working set, with columns L-AA provisionally charted from abstracts |
| `search_string.txt` | - | The query, by block and as a single line |
| `search_log.csv` | - | Search-log row in the protocol's format (item 28) |
| `seed_check.csv` | 13 | Seed retrieval, item 22 validation |

1 + 2 + 3 = 3,118. All four CSVs share the 32 columns of `ref-log-template/landscape_literature_template.csv`.

No records are awaiting a judgement call. The 15 that were held for human review were excluded by the WG as E5.

## Where each criterion is applied
**In the search string:** E3 (not English) and E4 (pre-2010) via limits; E5 (non-pharmaceutical context) via the #4 NOT block; item 20's Population via block #1, which covers the full list of complex in vitro systems including air-liquid interface, organotypic, microtissue, bioprinted, precision-cut, perfused culture and co-culture in a complex context.

Block #2 suppresses MeSH explosion on its two generic headings. `"Models, Biological"[MeSH]` exploded to `Disease Models, Animal` and `"Computer Simulation"[MeSH]` to `Molecular Docking Simulation`, pulling in animal and docking studies that item 20 and Appendix C exclude as E7 or E8. Suppressing explosion cut retrieval from 4,593 to 3,118: animal-model records fell from 1,307 to 73, docking from 189 to 45.

**At title/abstract screening (applied, provisional):** decisions recorded in `screening_decision` and `exclusion_reason`, basis in `auto_flag`. Item 29 permits AI pre-screening provided a human makes every final decision.

| Reason | Basis | Rows |
|---|---|---|
| E1 | Review, systematic review, scoping review or meta-analysis. Retained as context references (item 47) | 1,071 |
| E6 | Not a human-relevant complex in vitro system: 156 with no platform term, 131 indexed with animal MeSH and no `Humans` MeSH | 287 |
| E9 | ML/AI or QSAR terms with no mechanistic model term | 222 |
| E2 | Preprint publication type | 33 |
| E5 | Non-pharmaceutical context. Flagged where environmental/NGRA and pharmaceutical terms both appear; decided by the WG, not by the search | 15 |

Applied in the order E1 - E2 - E6 - E9, so each row carries exactly one.

The animal arm of E6 enforces item 20's requirement that the in vitro system be human or human-relevant. A model built only on mouse in vivo data fails both Population (E6) and Concept (E8), and an in vitro system derived from animal cells fails Population. The rule fires only where a record is demonstrably MeSH-indexed - it must carry an animal heading - so unindexed records are not caught by it. It catches none of the 13 seed studies.

**Not applied - full text required:** E7 (no translating model) and E8 (model has no in vitro input).

## Provisional charting in `4_final.csv` (columns L-AA)
Filled from titles, abstracts and MeSH for all 1,490 rows, using the Appendix D controlled vocabularies - validated, zero violations. `contributor_comments` records that each row is auto-charted and unverified; `charting_status` stays `Draft`. Nothing here substitutes for charting against full text (items 40-43).

| Col | Field | Filled |
|---|---|---|
| L | nam_category | 86.3% |
| M | nam_sub_category | 99.3% |
| N | system_details | 0.0% |
| O | platform_vendor | 1.7% |
| P | organ_system | 88.5% |
| Q | cou | 22.4% |
| R | development_stage | 8.1% |
| S | decision_informed | 0.0% |
| T | translation_method | 7.1% |
| U | therapeutic_area | 64.9% |
| V | drug_modality | 9.6% |
| W | n_compounds | 1.2% |
| X | credibility | 3.9% |
| Y | benchmark_metric | 2.9% |
| Z | fda_principles_addressed | 2.3% |
| AA | three_rs_impact | 2.6% |

`system_details` and `decision_informed` are blank: neither can be read from an abstract without guessing. Development stage, credibility, benchmark metrics, 3Rs impact and FDA principles are nearly always full-text-only.

`nam_category` is `Hybrid (in vitro + in silico)` for 1,286 rows and blank for 204. Of those marked Hybrid, **894 rest on MeSH indexing alone** with no model term in the abstract; those rows say so in `contributor_comments` and are the first to check for E7/E8.

## What still needs people
- **Confirm the title/abstract screen** per items 29 and 33: two independent reviewers, Cohen's kappa calibration, third reviewer resolving conflicts. `auto_flag` records the basis for every decision so they can be audited.
- **Full-text screening** of `4_final.csv` for E7 and E8, starting with the 894 MeSH-only rows.
- **Review NAMWG-0023** (PMID 33385970). No longer retrieved: its only block #2 match was the animal-model explosion. It is a mouse xenograft ADC study, so whether it belongs in the seed set is worth revisiting. The reason is recorded in `search_log.csv` as item 22 requires.
- Charting: `verified_by` and the full-text-only fields are blank.

## Notes
- Record IDs run from NAMWG-0024 upward in retrieval order; the 12 retrieved seeds and the retrieved background references keep their existing IDs. IDs were reassigned when the strategy changed and were never used for screening.
- `article_type` is derived from PubMed publication types and needs screener confirmation.
- Still to do at the search level: deduplicate against Europe PMC and Lens.org (item 29), and add the ~10 WG-nominated seed studies to re-check recall.
