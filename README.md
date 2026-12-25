# NAMs landscape analysis

Working repository for the NAM-WG scoping review
**"Quantitative Pharmacology as the Translation Layer for Complex In Vitro NAMs"**.

This NAMs literature review aims to evaluate: *when a complex in vitro system -
an organoid, spheroid, MPS or organ-on-chip - is paired with a quantitative model, what
does that pairing let you decide that the system alone would not?* A literature is in scope when it has (a) a human-relevant complex in vitro system, (b) a mathematical or computational model built on data from that system, and (c) a result that reaches beyond system only, i.e., either a human or in vivo parameter of interest (clearance, plasma profile, tissue exposure, clinical/experimental outcome) or an in vivo experiment reduced, replaced or refined (3Rs).

## Layout

| Path | What is in it |
|---|---|
| `1_protocol/` | The protocol. `NAM_WG_scoping_review_OSF_draft2.docx` is current; draft1 is kept for history. Item 20 is PCC eligibility, Appendix A.3 the search string, Appendix C the exclusion reasons, Appendix D the charting vocabularies |
| `2_ref-log/` | Every retrieved record and the decision made about it, stage by stage. Start at `2_ref-log/README.md` |
| `2_ref-log/4_review.csv` | The working review table: 1,490 records, full-text screen and charting |
| `2_ref-log/5_final_included.csv` | The 141 included studies - the evidence set for synthesis |
| `2_ref-log/fulltext/` | PDFs for paywalled papers, and `fulltextneeded.txt`, the standing request list |
| `2_ref-log/scripts/` | Retrieval, charting and screening scripts |
| `skills/nam-landscape-review/` | The agent skill that screens and charts rows into `4_review.csv` in the WG's style |

## How the review runs

**1. Search.** PubMed/MEDLINE via NCBI E-utilities, 2026-11-30, using Appendix A.3 of the
protocol. 3,034 records after the version limit. Recall checked against 13 seed studies:
12 found (92.3%). Query in `2_ref-log/0_search_string.txt`, log in `0_search_log.csv`,
recall in `3_seed_check.csv`.

**2. Title/abstract screen.** Could this paper be relevant, judged from title, abstract,
MeSH and publication type. One E-code per excluded record. 1,417 passed
(`1_search_include.csv`), 1,612 were excluded (`2_search_excluded.csv`). E7 and E8 - no
translating model, and model with no in vitro input - cannot be decided here and are left
to the next stage.

**3. Full-text screen and charting.** Does the paper actually do the thing, judged from the
Methods, with the controlled vocabularies in `2_ref-log/landscape_data_dictionary.csv`. The
table is `2_ref-log/4_review.csv`: 1,490 rows - the 1,417 stage-2 candidates plus 73 rows
re-opened or held back from stage 1. Result: **141 include, 1,349 exclude**, copied to
`2_ref-log/5_final_included.csv`.

**4. Synthesis.** Not started.

`2_ref-log/README.md` has the flow diagram, the per-criterion counts for both screens and
the breakdown of the 141 included studies.

## Reading the review table

`4_review.csv` has 15 columns, defined in `landscape_data_dictionary.csv`: `identifier`,
`title`, `year`, the decision (`screening_decision`, `exclusion_reason`), the charting
fields (`development_stage`, `drug_modality`, `nam_category`, `nam_sub_category`,
`organ_system`, `cou`, `therapeutic_area`, `three_rs_impact`) and the provenance fields
(`full_text_reviewed`, `verified_by`).

**`verified_by` says who stands behind the row.** A WG member's name means a person checked
it. `Claude skill` means the row was drafted by the skill and still needs a person: it
carries a decision so the table is complete, not because the decision is settled. 1,476 of
the 1,490 rows currently say `Claude skill`. Verifying a row means reading it, correcting it
if needed, and putting your own name in that column.

## Working on it

- Charting more rows, or re-screening after a PDF arrives: use the `nam-landscape-review`
  skill, which knows the paths, the vocabularies and the WG's calibration examples.
- After any decision change, regenerate `5_final_included.csv` from `4_review.csv` - it is
  a derived file and is never edited by hand.
- CSVs are UTF-8 with CRLF line endings; keep the column order.
