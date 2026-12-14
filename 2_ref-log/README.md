# 2_ref-log - search, screening and charting record

This folder holds every record retrieved for the NAM-WG scoping review
**"Quantitative Pharmacology as the Translation Layer for Complex In Vitro NAMs"**,
together with the decision made about it at each stage. The protocol is
`../1_protocol/NAM_WG_scoping_review_OSF_draft2.docx`; the files here are the evidence
for items 22, 28, 29 and 33 of that protocol.

## Flow of the search and review

```
          PubMed / MEDLINE, NCBI E-utilities, run 2026-11-30
          query = protocol Appendix A.3  ->  0_search_string.txt
                              |
                              |  v0.1  3,118 hits
                              |  v0.2  3,034 hits  (adds NOT preprint[pt] NOT pubstatusaheadofprint)
                              v
            +---------------------------------------+
            |  STAGE 1  title / abstract screen      |   log: 0_search_log.csv
            |  E1-E6, E9, E10 (one reason per row)   |   recall: 3_seed_check.csv (12/13 seeds, 92.3%)
            +---------------------------------------+
                   |                         |
      1,417 include |                         | 1,612 exclude
                   v                         v
        1_search_include.csv          2_search_excluded.csv
                   |
                   |  + 48 rows excluded as E10 by the AI pre-screen, re-opened at full text
                   |  + 25 rows held back from stage 1 (5 E10 judgement calls,
                   |    20 records the v0.2 version limit removed after charting)
                   v
            +---------------------------------------+
            |  STAGE 2  full-text screen + charting  |   table: 4_review.csv (1,490 rows)
            |  inclusion = human complex in vitro    |   dictionary: landscape_data_dictionary.csv
            |  system + a model built on its data    |   missing PDFs: fulltext/fulltextneeded.txt
            |  that reaches a human or 3Rs endpoint  |
            +---------------------------------------+
                   |                         |
        141 include |                         | 1,349 exclude
                   v                         v
        5_final_included.csv          (stay in 4_review.csv with
        (the charted evidence set)     their exclusion_reason)
                   |
                   v
            STAGE 3  synthesis - not started
```

Stage 1 asks *could this paper be relevant*, from title, abstract, MeSH and publication
type. Stage 2 asks *does it actually do the thing*, which usually needs the Methods: the
model decides inclusion and abstracts often do not name it. The two stages therefore use
different exclusion vocabularies - E-codes at stage 1, the WG's plain-language labels at
stage 2 - and a stage-1 include is not a claim about the paper, only that it could not be
ruled out from the abstract.

## Files

| File | Rows | What it is |
|---|---|---|
| `0_search_string.txt` | - | The query, by block and as a single line |
| `0_search_log.csv` | 2 | Search-log rows in the protocol's format (item 28), one per string version |
| `1_search_include.csv` | 1,417 | Passed the title/abstract screen (32 columns) |
| `2_search_excluded.csv` | 1,612 | Excluded at title/abstract, one E-code each in `exclusion_reason` |
| `3_seed_check.csv` | 13 | Seed-study retrieval, item 22 validation |
| `4_review.csv` | 1,490 | **The working review table** (15 columns): full-text screen and charting |
| `5_final_included.csv` | 141 | The Include rows of `4_review.csv`, copied verbatim - the evidence set for synthesis |
| `landscape_data_dictionary.csv` | 15 | Field definitions and allowed values for `4_review.csv`. Re-read it before charting |
| `fulltext/` | - | `<PMID>.pdf` for paywalled papers, plus `fulltextneeded.txt`, the standing request list |
| `scripts/` | - | Fetch (`fetch_pm.py`, `fetch_pmc.py`, `parse_pm.py`), charting (`chart.py`), E10 candidates, and the historical v0.2 screening script |

`5_final_included.csv` is derived, never edited: regenerate it from `4_review.csv` whenever
a decision changes.

## Stage 1 - the search and the title/abstract screen

Run 2026-11-30 against PubMed via NCBI E-utilities. **3,034 records retrieved; 12 of 13
seed studies found (92.3%, above the 90% target in item 22).** The miss, NAMWG-0023
(PMID 33385970), matched block #2 only through the animal-model MeSH explosion that v0.1
suppressed; it is a mouse xenograft ADC study, so whether it belongs in the seed set is
worth revisiting.

**v0.2 (2026-11-30)** added two criteria agreed after a WG review. E2 now covers every
non-final version (preprints, drafts, accepted manuscripts, uncorrected proofs ahead of
print) and is applied in the search with `NOT preprint[pt] NOT pubstatusaheadofprint`:
this removed 84 of the 3,118 v0.1 records (33 preprints, 51 ahead of print; 20 of them
were includes, 31 were already excluded for another reason) and no seed. New E10 excludes
records whose only in silico part supports design, operation or characterisation of the in
vitro system (CFD, finite-element flow/shear/oxygen models, digital twins of the device);
it is applied at screening. Removed records' IDs are retired, not reused.

### Where each criterion is applied

**In the search string:** E2 (non-final versions), E3 (not English) and E4 (pre-2010) via
limits; E5 (non-pharmaceutical context) via the #4 NOT block; item 20's Population via
block #1, which covers the full list of complex in vitro systems including air-liquid
interface, organotypic, microtissue, bioprinted, precision-cut, perfused culture and
co-culture in a complex context.

Block #2 suppresses MeSH explosion on its two generic headings. `"Models, Biological"[MeSH]`
exploded to `Disease Models, Animal` and `"Computer Simulation"[MeSH]` to
`Molecular Docking Simulation`, pulling in animal and docking studies that item 20 and
Appendix C exclude as E7 or E8. Suppressing explosion cut retrieval from 4,593 to 3,118:
animal-model records fell from 1,307 to 73, docking from 189 to 45.

**At title/abstract screening:** decisions in `screening_decision` and `exclusion_reason`,
basis in `auto_flag`. Item 29 permits AI pre-screening provided a human makes every final
decision.

| Reason | Basis | Rows |
|---|---|---|
| E1 | Review, systematic review, scoping review or meta-analysis. Retained as context references (item 47) | 1,049 |
| E6 | Not a human-relevant complex in vitro system: no platform term, or indexed with animal MeSH and no `Humans` MeSH | 282 |
| E9 | ML/AI or QSAR terms with no mechanistic model term | 218 |
| E10 | In silico part only supports design/operation/characterisation of the in vitro system | 48 |
| E5 | Non-pharmaceutical context, decided by the WG rather than by the search | 15 |

Applied in the order E1 - E2 - E6 - E9 - E10, so each row carries exactly one. E2 has no
rows: the version limit removes those records before screening. The animal arm of E6 fires
only where a record is demonstrably MeSH-indexed, so unindexed records are not caught by
it; it catches none of the seeds.

**Not applied at stage 1 - full text required:** E7 (no translating model) and E8 (model
has no in vitro input). These are what stage 2 is for.

## Stage 2 - the full-text screen and charting (`4_review.csv`)

1,490 rows: the 1,417 stage-1 includes, the 48 rows the AI pre-screen excluded as E10
(re-opened because E10 can hide in full text), and 25 rows held back from stage 1 - the 5
E10 judgement calls and the 20 includes the v0.2 version limit removed. The 20 are worth a
WG decision: under v0.2 they are out of scope, but they were charted before the limit was
agreed.

Text came from PubMed (title, abstract, keywords, MeSH, publication types) and, where
available, PMC open-access full text; 777 of the 1,490 rows were decided with full text
(`full_text_reviewed = Y`), 713 from the abstract alone. Records that need a PDF are listed
in `fulltext/fulltextneeded.txt` (80 entries).

**Inclusion is deliberately generous.** A paper is in if it has (a) a human or
human-relevant complex in vitro system - organoid, spheroid or other 3D culture, MPS,
organ-on-chip, air-liquid interface, iPSC-derived tissue, perfused or 3D co-culture - and
(b) a mathematical or computational model built on data from that system, which (c) reaches
beyond the culture: either to a human or in vivo quantity (the **endpoint route**: clearance,
plasma profile, tissue exposure, clinical outcome) or by displacing an animal experiment
(the **3Rs route**). Basic science counts: ion-channel modelling in glioblastoma spheroids
and sodium transport in kidney tubuloids are both Include, stage Exploratory.

Exclusions use the WG's plain-language labels, not E-codes:

| Reason | Rows | When |
|---|---|---|
| `In vitro only` | 961 | In vitro readouts with no model translating them, or no complex system worth charting |
| `Design of MPS model (CFD)` | 76 | The only in silico part designs, operates or characterises the device |
| `No in vitro input` | 71 | Purely computational: built on published, in vivo or literature data |
| `Review/Perspective` | 61 | Review, perspective, commentary, editorial, book chapter |
| `Not human-relevant system` | 55 | The complex system is rodent, porcine or avian |
| `NOT drug` | 41 | Context is not pharmaceutical: nanomaterials, tobacco, radiation, diagnostics, cosmetics |
| `In vivo data` | 28 | The model is built or calibrated mainly on animal in vivo data |
| `NGRA` | 28 | Environmental chemical exposure or risk assessment |
| `Review` | 28 | Review article without a perspective framing |
| `ML/AI only` | 15 | The only in silico part is a classifier of assay output |
| `Forum/workshop report` | 10 | Society forum, working-group opinion, meeting report |
| `food safety` | 7 | Food-safety NAMs |

Two labels may be combined with "; " (e.g. `NOT drug; No in vitro input`). Counts above
total more than 1,349 for that reason.

## Stage 2 result - the 141 included studies (`5_final_included.csv`)

| Cut | Breakdown |
|---|---|
| Development stage | Exploratory 75, Retrospective 53, Discovery 6, Clinical dev 4, Preclinical dev 3 |
| Context of use | PK/exposure 57, Efficacy 34, Target/mechanism 25, Safety - acute 13, Safety - chronic 6, Dose selection 6 |
| In vitro system | Spheroid/3D culture 52, Other in vitro 33, MPS 24, Organ-on-chip 19, Organoid 17 |
| Model type | Other in silico (mechanistic transport, growth, electrophysiology) 97, PK/PD 19, PBPK 18, QSP 4, QST 4 |
| Organ | Tumor 59, Liver 39, Intestine 25, Heart 18, Multi-organ 10, Lung 10, Kidney 9, Brain/CNS 9 |
| Modality | Small molecule 106, none/NA 17, Biologic 9, Other 5, ADC 1, Oligonucleotide 1 |
| 3Rs | Replace 138, Reduce 2, Not discussed 1 |

Four families carry most of the set: liver and kidney MPS clearance and IVIVE studies;
coupled gut-liver and multi-organ PK platforms; tumour-spheroid transport, growth and
resistance models; and hiPSC-cardiomyocyte in silico maturation and proarrhythmia models.

## What still needs people

- **`verified_by` is the gate.** 1,476 of the 1,490 rows say `Claude skill`: drafted by the
  `nam-landscape-review` skill and **not yet verified**. 14 rows say `Krina`. A WG member
  checks a row and replaces the value with their own name; nothing here is final until then.
- **Confirm the title/abstract screen** per items 29 and 33: two independent reviewers,
  Cohen's kappa calibration, a third resolving conflicts. `auto_flag` records the basis for
  every stage-1 decision so they can be audited.
- **Work through `fulltext/fulltextneeded.txt`** (80 entries): drop `<PMID>.pdf` into
  `fulltext/` and ask the skill to re-screen. Some entries are scope questions for the WG
  rather than missing text - in particular whether inhaled-nanomaterial biokinetics studies
  that combine an air-liquid interface system with a PBPK model should stay out as `NOT drug`,
  and whether multi-MPS design papers whose scaling objective is human exposure are in.
- **Decide the 20 version-limit rows** described above.
- **Deduplicate against Europe PMC and Lens.org** (item 29) and add the ~10 WG-nominated
  seed studies to re-check recall.
- **Stage 3 synthesis** has not started.

## Notes

- Record IDs run from NAMWG-0024 upward in retrieval order; retrieved seeds and background
  references keep their existing IDs. IDs were reassigned when the strategy changed and were
  never used for screening.
- `article_type` in the stage-1 files is derived from PubMed publication types and needs
  screener confirmation.
- All CSVs are UTF-8 with CRLF line endings. The stage-1 files share the 32 columns of the
  literature template; `4_review.csv` and `5_final_included.csv` share the 15 columns in
  `landscape_data_dictionary.csv`.
- Folder names changed on 2026-12-13: `ref-log-1`, `ref-log-template` and `fulltext` were
  merged into `2_ref-log`, and the review table was renamed from `3_review.csv` to
  `4_review.csv`. Older scripts and notes may still use the former names.
