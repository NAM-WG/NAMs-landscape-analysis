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

## What still needs people

- **Verify the rows.** Nothing is final until a WG member's name stands in `verified_by`.
- **Work through `1_ref-log/fulltext/fulltext_requests.txt`** (27 records): drop `<PMID>.pdf`
  into that folder and ask the skill to re-screen. These are questions reading the paper
  would answer.
- **Rule on `1_ref-log/wg_scope_questions.txt`** (27 records): these turn on what the
  criteria mean, not on what the paper says, so no PDF settles them - in particular whether
  constraint-based and genome-scale metabolic models count under criterion (b), whether a
  model that stays inside the culture displaces an animal experiment, whether protocol
  chapters count as primary studies, and whether the drug-context rule should admit
  nanomaterial and environmental-chemical biokinetics work. Write each ruling into the
  skill: it usually reaches beyond the one record. **21 of the 144 selected studies sit on
  one of these two lists.**
- **Decide the 20 version-limit rows**: charted before the v0.2 version limit was agreed,
  and out of scope under it.
- **Revisit seed NAMWG-0023** (PMID 33385970), a mouse xenograft study the search misses
  and that may not belong in the seed set.
- **Deduplicate against Europe PMC and Lens.org**, and add the WG-nominated seeds to
  re-check recall.
- **Synthesis** has not started.

## Working on it

- Charting more rows, or re-screening after a PDF arrives: use the `nam-landscape-review`
  skill, which knows the paths, the vocabularies and the WG's calibration examples.
- After any decision change, regenerate `5_final_included.csv` from `4_review.csv` - it is
  a derived file and is never edited by hand.
- CSVs are UTF-8 with CRLF line endings; keep the column order.
- Record IDs run from NAMWG-0024 upward in retrieval order; retrieved seeds and background
  references keep their existing IDs.
