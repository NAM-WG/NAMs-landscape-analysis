# NAMs landscape analysis

Working repository for the NAM-WG review
**"Quantitative Pharmacology as the Translation Layer for Complex In Vitro NAMs"**.

The review asks: when a complex in vitro system - an organoid, spheroid, MPS or
organ-on-chip - is paired with a quantitative model, what does that pairing let you decide
that the system alone would not? A paper is in scope when it has (a) a human-relevant
complex in vitro system, (b) a mathematical or computational model built on data from that
system, and (c) a result that reaches beyond the system alone: either a human or in vivo
quantity (clearance, plasma profile, tissue exposure, clinical outcome) or an animal
experiment displaced (3Rs).

**Start with `2_ref-selected/Literature_Review_Method.docx`.** It documents the whole method
step by step - eligibility, the search string, how the screening skill was built, both
screens and the selected set - and carries the stage-by-stage counts.

## Layout

| Path | What is in it |
|---|---|
| `2_ref-selected/Literature_Review_Method.docx` | **The methods document.** How the search, screening and selection were done |
| `2_ref-selected/4_review.csv` | The working review table: 1,490 records, full-text screen and charting |
| `2_ref-selected/5_final_included.csv` | The 144 selected papers - the evidence set for synthesis |
| `1_ref-log/` | The search and screening record: query, logs, seed check, stage-1 decisions |
| `1_ref-log/landscape_data_dictionary.csv` | Field definitions and allowed values for the review table |
| `1_ref-log/fulltext/fulltext_requests.txt` | 27 records where reading the paper would settle the question; drop `<PMID>.pdf` in this folder |
| `1_ref-log/wg_scope_questions.txt` | 27 records needing a WG ruling on what the criteria mean |
| `1_ref-log/scripts/` | Retrieval and screening-support scripts |
| `1_ref-log/archive/` | Superseded files: the 32-column stage-1 exports and a historical one-off script |
| `skills/nam-landscape-review/` | The screening skill: rules, vocabularies and the WG's calibration examples |
| `Old_protocol/` | Earlier OSF registration-style drafts, kept for history. Superseded by the methods document |

## Where the numbers come from

PubMed/MEDLINE via NCBI E-utilities, run 2026-11-30. 3,034 records under search v0.2;
seed recall 12/13 (92.3%). Title/abstract screen: 1,417 passed, 1,612 excluded. Full-text
screen of 1,490 rows: **144 include, 1,346 exclude.** The methods document explains every
step and gives the per-criterion counts and the breakdown of the 144.

## Reading the review table

`4_review.csv` has 15 columns, defined in `1_ref-log/landscape_data_dictionary.csv`:
`identifier`, `title`, `year`, the decision (`screening_decision`, `exclusion_reason`), the
charting fields (`development_stage`, `drug_modality`, `nam_category`, `nam_sub_category`,
`organ_system`, `cou`, `therapeutic_area`, `three_rs_impact`) and the provenance fields
(`full_text_reviewed`, `verified_by`).

**`verified_by` says who stands behind the row.** A WG member's name means a person checked
it. `Claude skill` means the row was drafted by the skill and still needs a person: it
carries a decision so the table is complete, not because the decision is settled.
**1,476 of the 1,490 rows currently say `Claude skill`; 14 say `Krina`.** Verifying a row
means reading it, correcting it if needed, and putting your own name in that column.
