---
name: nam-landscape-review
description: Screen and chart papers for the NAM-WG scoping review (complex in vitro + quantitative model) following the WG's reviewed examples, writing AI-drafted rows into the review table for a WG member to verify.
---

# NAM-WG landscape review: screen and chart papers in the WG's style

Use this when someone asks to review, screen or chart papers for the NAM-WG scoping review "Quantitative Pharmacology as the Translation Layer for Complex In Vitro NAMs".

## Repository

The review lives in the GitHub repository `NAM-WG/NAMs-landscape-analysis` (https://github.com/NAM-WG/NAMs-landscape-analysis). The user's **local clone is the current version**: it can be ahead of GitHub, so work from the local clone, not from GitHub. Don't assume where the clone sits on the user's computer. Find it among the connected folders, and if it isn't connected, ask the user to connect their local `NAMs-landscape-analysis` folder. All paths below are relative to the repository root, and the folder names carry numeric prefixes that the user changes as the repository is reorganised, so **list the top-level folders before using any path** and match by the part after the prefix. As of 29 December 2026 they are `Old_protocol/`, `1_ref-log/`, `2_ref-selected/` and `skills/`: the search and screening record stays in `1_ref-log/`, while the review table and the included set live in `2_ref-selected/`. If the user is working in a different reference-log folder, use that one in its place.

Key files:
- `2_ref-selected/4_review.csv`: the working review table, 15 columns. `verified_by` says who stands behind the row: a WG member's name means a person verified it, `Claude skill` means this skill drafted it and nobody has checked it yet, blank means it has not been screened at full text.
- `1_ref-log/landscape_data_dictionary.csv`: field definitions and allowed values. Re-read it each run, because it changes.
- `Old_protocol/NAM_WG_scoping_review_OSF_draft2.docx`: the current protocol. Item 20 is PCC eligibility, Appendix C the exclusion reasons, Appendix D the charting dictionary, Appendix E this skill's procedure. Draft 1 is kept for history.
- `1_ref-log/fulltext/`: PDFs the reviewer drops in for paywalled papers, named `<PMID>.pdf`.
- `2_ref-selected/5_final_included.csv`: the Include rows of the review table, copied verbatim. It is **derived**: regenerate it from `4_review.csv` at the end of any run that changes a decision, and never edit it by hand.
- `README.md`: the record of both screening stages and the current counts. Update its numbers when a run changes them.

## What this skill produces

The skill writes its screened values **straight into `2_ref-selected/4_review.csv`**, in the row for each paper, and a WG member then verifies them there (protocol draft 2, item 29 and Appendix E).

For every row screened:
- Fill `screening_decision`, `exclusion_reason`, `development_stage`, `drug_modality`, `nam_category`, `nam_sub_category`, `organ_system`, `cou`, `therapeutic_area` and `three_rs_impact` per the conventions below. Every field gets a value on an Include.
- Set `full_text_reviewed` = `Y` when the row was charted from PMC full text or a PDF, `N` when only the abstract was available.
- Set `verified_by` = `Claude skill`. Never write a person's name there: a WG member replaces `Claude skill` with their own name when they verify the row, and that is what marks it verified.
- Leave `identifier`, `title` and `year` untouched.

Rationale, confidence and anything the reviewer should look at are **not** stored in the table. They go in the run report in chat (see "Delivering a batch"). Rows screened earlier keep whatever a WG member set.

Before writing, re-read `4_review.csv` from disk, change only the rows in this batch, keep the file UTF-8 with CRLF line endings, and keep a copy of the file as it was in case the run has to be undone. After writing, check that exactly the expected number of rows differ and that no value breaks the dictionary's controlled lists.

## Picking rows

Unless the user names specific papers, take the next rows of 4_review.csv in file order whose `verified_by` is **blank** (not rows marked `Claude skill`, which are already screened and waiting for a person). The default batch is 10. For a bigger run, work in batches of about 50, write each batch to the file before starting the next so progress survives an interruption, and report after each batch. Re-read 4_review.csv at the start of every batch, because reviewers edit it in LibreOffice/Excel.

## Getting the text (in this order)

1. **PMC open access.** NCBI E-utilities is reachable from the cloud shell. Use efetch `db=pubmed` to get the abstract, MeSH, publication types and PMC id. If there is a PMC id, use efetch `db=pmc` and read the `<body>` paragraphs. `1_ref-log/scripts/fetch_pm.py`, `parse_pm.py` and `fetch_pmc.py` show the pattern. Batch IDs, and sleep 0.4 s between calls. Expect roughly half of recent records to have no open full text.
2. **PDF in `1_ref-log/fulltext/`.** List that folder at the start of every run and use any `<PMID>.pdf` that matches a row in the batch. Read it with the pdf-reading skill. The folder also holds `fulltext_requests.txt`, the standing request list described below.
3. **Abstract only.** Roughly half of recent records have no open full text and no PDF. **Decide them from the abstract.** If the abstract settles inclusion or exclusion, write the decision; don't hold the row back, mark it Unclear, or wait for a PDF. Set `full_text_reviewed` = `N` and say in the report which rows were abstract-only.

   The abstract usually is enough to decide when:
   - it says what the paper is: a commentary, perspective, review, roadmap or forum report;
   - the context is plainly outside scope: environmental or chemical risk assessment, food safety, cosmetics;
   - it names the translating model and what it was benchmarked against (PBPK against clinical DDI data, IVIVE against observed human clearance, a mechanistic growth or transport model fitted to the system) - that is an Include;
   - the only in silico work it names is from the "does not count" list below (docking, network pharmacology, omics analysis, an IC50 fit);
   - there is a complex system and the abstract names no model at all, after checking the keywords and MeSH too. Draft Exclude / `In vitro only` and say in the report that a model could still be hiding in the full text.

   Leave confidence High only where the abstract is conclusive on its own, as in the first four cases above. Give at most Medium where the deciding fact is one abstracts routinely omit - which species the cells came from, whether a named model takes in vitro data as input, whether a chip model goes beyond the device - and name that specific doubt in the report so the WG member knows what to look for. Ask the user for a PDF only when the paper looks like a likely Include and the abstract cannot settle it.

Always look at the Methods section for the model, and at the cell sources for the species. Abstracts often don't name the model or admit that the cells are rodent, and both decide inclusion. A fast way through a full text is to pull the sentences that match model and species terms rather than reading every paragraph.

## Asking for full text: `1_ref-log/fulltext/fulltext_requests.txt`

A record with no PMC full text and no PDF is still decided from its abstract, but some of those decisions rest on less than others. Those go on a standing request list at `1_ref-log/fulltext/fulltext_requests.txt`, which the WG works through by dropping PDFs into the same folder.

**Two lists, two actions.** `fulltext_requests.txt` is for questions a PDF would settle: whether a model is actually run, whose data it was built on, what the in vivo comparator is, which species the cells came from. A question about what the criteria *mean* - whether a kind of model counts under (b), whether something displaces an animal experiment, whether a context is in scope - goes instead to `1_ref-log/wg_scope_questions.txt`. No PDF settles those; they need a WG ruling, and the ruling usually reaches beyond the one record, so it is written back into this skill as a rule or worked example. Decide which list an entry belongs on by asking what would resolve it: reading the paper, or a decision about the rule.

**Append to this file at the end of every batch. Never regenerate it** - earlier entries belong to rows the WG may still be sourcing. Keep entries in the order they were added, and correct the count in the header when you add some.

What earns an entry: the row has no PMC full text, and the full text could plausibly change the decision. Typically one of
- a verified or drafted Include whose model you cannot characterise from the abstract;
- an exclusion under criterion (c) where a clinical or in vivo comparator might exist in the full text;
- a strong complex system with no model named in the abstract, keywords or MeSH;
- an in silico component the abstract names but does not describe ("in silico analyses", "computational approaches", "predictive modeling");
- a species or calibration question the abstract leaves open.

What does not earn an entry: anything the abstract settles on its own terms - reviews and commentaries, plainly out-of-scope contexts, docking-only or omics-only studies, and includes that name both their model and its benchmark. Most abstract-only rows fall here; roughly one in five earns an entry.

One entry per record, in this shape:

```
PMID 43050779   (2026)
  Title:    <full title>
  Current:  Exclude / In vitro only   [verified_by: Claude skill]
  Check:    <the specific question the full text would answer, and what it would change>
```

Write the file UTF-8 with CRLF line endings, wrapped to about 96 columns, and keep the header and the closing "How to use this file" instructions so it stands alone for a reader who was not in the session.

When a PDF appears for a listed PMID: re-screen that row from the PDF, update `4_review.csv`, delete the entry from `fulltext_requests.txt`, and say in the report what the decision was before and after. If the PDF still does not settle it, keep the entry and sharpen the `Check:` line rather than removing it.

## Screening rules

A paper is in only if it has all three of:
- **(a) a human or human-relevant complex in vitro system** - organoid, spheroid/3D, MPS, organ-on-chip, ALI, co-culture in a 3D or perfused context, iPSC-derived tissue (monolayers included, see below);
- **(b) a mathematical or computational model that uses data from that system**; and
- **(c) the model reaches beyond the culture**, by either of two routes. **The endpoint route:** it carries the system's data to an in vivo or human outcome - PK, exposure, dose, bioavailability, clearance, permeability against human values, efficacy or toxicity in a patient, a clinical incidence or a clinical benchmark. **The 3Rs route:** from a human or patient-derived system, it answers a question that is conventionally answered in an animal, so that the modelling and the in vitro work together displace an animal experiment. A model that fits the system's own readouts, stops there, and replaces no animal study does not qualify, however mechanistic it is.

(c) is the WG's decision of December 2026. The endpoint route came first, to keep the map on the translation layer; the 3Rs route was added later that month, after the WG re-reviewed rows the endpoint rule alone had put out. Ask two questions of every candidate, in this order: what human or in vivo quantity does this model produce or predict, and, if none, what animal experiment does this work displace? A paper that answers neither is **Exclude / `In vitro only`**.

**A model of human physiology that the in vitro data calibrate passes (c).** Ask what the model represents, not only where its numbers came from. A published human nephron, liver or cardiac model whose parameters are fitted to a tubuloid, spheroid or chip is translational: the organ is the frame and the system supplies the parameters. A model written for the culture itself - the diameter of this organoid, the survival of this spheroid - is not, even when the mathematics is identical in form; it fails this route, and comes in, if at all, on the 3Rs route below.

**A model that stands in for the body passes (c), even with no clinical benchmark.** In a hybrid or virtual-organ platform, in silico compartments represent the organs the chip does not contain - a virtual pancreas, liver or circulation wired to the real tissue, often in a real-time feedback loop - and what the model produces is a systemic quantity: a whole-body glucose-insulin response, a plasma concentration, a systemic clearance. The endpoint is at body level, so the paper is an Include even where nothing is compared against measured human or animal data. Judge (c) by the level the model's output sits at, not by whether a validation dataset exists. The contrast to hold onto: an ODE network spanning pancreas, muscle, vessels and liver around a muscle chip is in; a finite-element model of the concentration inside one microtissue is out.

**A model that displaces an animal experiment passes (c), even with no human endpoint.** Where the system is human or patient-derived and the model, with the in vitro data, answers a question that is conventionally put to an animal, the 3Rs substitution is itself the translational link. Tumour growth, carrying capacity and therapy response in patient-derived organoids or spheroids are the clearest case: that is what a xenograft study measures. So are radiation and drug response of a human tumour 3D culture, resistance evolution and treatment scheduling, enzyme induction and its rate constants in human hepatocyte spheroids, and the electrophysiology of human iPSC-derived myocytes where a rodent or dog study would otherwise have been run. Chart these `Exploratory`, or `Retrospective` where clinical drugs and schedules are benchmarked against known clinical or in vivo results. The system must still be human or patient-derived: an animal-derived system fails (a), and the 3Rs route cannot rescue it.

**What the 3Rs route does not cover.** A sentence about reducing animal use in the introduction or discussion is not enough; nearly every complex in vitro paper has one. The test is whether an animal experiment is actually displaced. A model of the culture process or the apparatus is not: bioprinting and spheroid-fusion models, assay-analysis and normalisation methods (clonogenic plating efficiency, curve-fitting tools), and transport or oxygen models whose prediction is the concentration field inside a construct or device stay Exclude. No animal study measured those in the first place.

Be careful with two shapes that look translational and are not: a model whose output is a within-system parameter (a diffusivity, a doubling time, an EC50, a fitted rate constant) with no human comparator, and a paper whose only clinical content is motivation in the introduction or a qualitative remark that the system resembles tissue. Neither passes the endpoint route - but test the 3Rs route before excluding, because a within-system parameter can still be the answer to a question that would otherwise have been put to an animal.

What does **not** count as the model in (b), because it does not use the in vitro data to describe or predict anything:
- Molecular docking, virtual screening, molecular dynamics, pharmacophore or ADMET prediction, network pharmacology, homology modelling. These run on structures and databases, not on the experiment's own readouts.
- Transcriptomic and other omics analysis: differential expression, PCA, GSEA, STRING or Reactome networks, scRNA-seq annotation, cell-cell signalling inference (e.g. CellChat), deconvolution.
- Image analysis, segmentation and tracking, however elaborate, and curve fitting that only reports an IC50, a growth rate, a synergy score (Bliss, Loewe, ZIP) or a permeability (Papp) with nothing to compare it against.
A paper whose only in silico part is one of these is Exclude / `In vitro only`, even when the abstract calls it "integrated in silico and in vitro" or "in silico-assisted".

`In vitro only` is one label for both shapes that fail here: a paper with no model at all (or only docking, omics or a bare curve fit), and a paper with a genuine model that stays inside the culture and displaces no animal experiment. The WG merged the former `In vitro data` and `In vitro model only` into it in December 2026; rows screened before that carry one of the old labels and mean the same thing.

**An in vitro-in vivo correlation counts as the model, even when it is only a regression.** What matters is whether a quantitative link is made from the system's own readouts to a human or in vivo outcome: measured Papp regressed against known human fraction absorbed, Km fits plus an in vitro-in vivo permeability correlation, predicted versus observed human clearance. Those are Include. The same measurement with no human or in vivo comparator is not: a 2D-versus-3D permeability comparison, a TEER time course, a Papp reported on its own. The line is the comparator, not the sophistication of the maths. Chart such a paper's model term as `Other in silico` unless it names PBPK, QSP, QST or PK/PD.

Exclude, and use the WG's plain-language labels in `exclusion_reason`, not E-codes:

| Label | When |
|---|---|
| `Review` / `Review/Perspective` | Review, perspective, commentary, roadmap, or an opinion piece (e.g. an FDA roadmap commentary, or a paper that calls itself "the herein commentary") |
| `Forum/workshop report` | Society forum, working-group opinion, meeting report |
| `NOT drug` | Context isn't pharmaceutical (chemical or risk-assessment QIVIVE, etc.) |
| `NGRA` | Environmental chemical exposure or risk assessment (e.g. placenta-on-chip exposed to environmental metals, PFOA human-equivalent doses, disinfection byproducts) |
| `food safety` | Food-safety NAMs, including mycotoxin toxicity |
| `In vitro only` | The paper fails the model criterion, in either shape: no model at all (in vitro readouts only, or only docking, omics or a bare curve fit), or a genuine model that stays inside the culture and displaces no animal experiment. Do not add it as a second label to a paper excluded on another ground unless the modelling would have failed too had that ground not applied |
| `In vivo data` | The model is built or calibrated mainly on animal in vivo data (e.g. a 3D co-culture plus mouse study where the model fits the mouse data), or the in vitro system is derived from an animal model built for the study |
| `Not human-relevant system` | The in vitro system is derived from animal cells (primary rodent cells, rodent cell lines, rodent-hybrid lines), or there is no biological in vitro system at all (e.g. "spheroids" that are drug-formulation beads tested only by dissolution). Item 20's Population criterion, E6 |
| `ML/AI only` | The in silico part is machine learning, deep learning, an LLM or QSAR with no mechanistic component: a synergy-prediction LLM, an AI "virtual cell", a literature-mining or gene-signature repurposing pipeline. E9. ML stays in only when coupled to a mechanistic model |
| `No in vitro input` | The paper has no in vitro data of its own: a simulator or software release, a virtual-construct generator, a dosimetry or growth study run on a computationally generated spheroid. The model may be excellent; it simply has nothing from a real system in it. Item 20's Concept criterion, E8. Set `nam_category` to `NA` |
| `Design of MPS model (CFD)` | The only in silico part designs, operates or characterises the device: CFD, FEM flow/shear/oxygen, a device digital twin, or a finite-element transport model whose prediction is the concentration or timing inside the device rather than a drug or tissue outcome. If the same paper also models drug transport in the body, PK or a tumour/tissue response, it stays in. Lead with this label when the modelling is the clearer failure, even where the system also fails on species |

Two labels can be combined with "; " (e.g. `Review; NOT drug`, `food safety; In vitro only`). For includes, `exclusion_reason` = `NA`.

**iPSC-derived systems qualify, monolayers included.** Item 20's "iPSC-derived tissues" covers iPSC-derived cardiomyocytes, neurons, hepatocyte-like cells and the like even when they are grown as a monolayer, so an hiPSC-CM ionic model or an iPSC-neuron study is eligible on the Population criterion and turns on whether a qualifying model is present. Chart the in vitro term as `Other in vitro`, not `Standard 2D/primary cells`.

A plain 2D culture of an immortalised or primary line (HepG2, Caco-2, A549, HEp-2, primary hepatocytes in monolayer) still does not qualify on its own. Neither does a system whose model is built on animal cells: where the model's own data come from rodent primary cells and the human iPSC arm is only a side validation, the paper is Exclude / `Not human-relevant system`.

If a paper has a complex system but you cannot find any model in the full text, draft it as Exclude / `In vitro only` and say so in the report. Don't leave `nam_category` blank on an include.

A purely in silico paper with no in vitro data of its own gets `No in vitro input` with `nam_category` = `NA`. Keep this apart from `ML/AI only`: a machine-learning paper trained on patient or public data is `ML/AI only` (E9), while `No in vitro input` is for a model of any kind, mechanistic ones included, that never touches a real system (E8). Keep it apart from `Design of MPS model (CFD)` too: that label is for a model fitted to or built around a real device.

Every row gets a decision. `Unclear` is for a paper where the WG's own rules conflict, not for one you have not finished reading: if the text is thin, decide on what the record shows and name the doubt in the report.

## Charting conventions

**Includes**
- `nam_category`: `Hybrid (in vitro + in silico)` (nearly always).
- `nam_sub_category`: one in vitro term plus one model term, from the dictionary's controlled list.
  - Pick the single best in vitro term. Don't double-tag MPS and Organ-on-chip: use `Microphysiological system (MPS)` for perfused or multi-compartment systems described as MPS, and `Organ-on-chip` for chip papers.
  - Air-liquid interface and similar systems go under `Other in vitro`, not Spheroid. So do engineered tissue constructs, bioprinted constructs and organotypic/precision-cut slices.
  - Name the main model only: `PBPK` if a PBPK model carries the result, without adding `PK/PD` because PD appears somewhere. Mechanistic tumour-growth, transport, electrophysiology, IVIVE and ODE models are `Other in silico`.
  - Several in vitro terms are fine when the paper truly uses several systems (e.g. `Organoid; Spheroid/3D culture; Other in silico`).
- `organ_system`:
  - Name the organs the model or system actually represents, in the vocabulary already used in 4_review.csv: Tumor, Liver, Kidney, Lung, Intestine, Brain/CNS, Heart, Skin, Vasculature, Placenta, Pancreas, Bone/marrow, Eye, Multi-organ, etc.
  - Be specific: `Placenta`, not "Reproductive".
  - Add organs that appear in the model (e.g. Liver for systemic PK of an inhaled ASO).
  - Drop organs that only appear in the background or in cell-line names.
  - Use `Tumor` plus the tissue for cancer models (e.g. `Tumor; Pancreas`). Where the tissue has no term in the vocabulary (stomach, breast, prostate, oral), use `Tumor` alone rather than inventing one.
- `development_stage`:
  - `Exploratory`: academic proof of concept or mechanism. Most academic method papers go here, including ones that test known drugs only to demonstrate the method.
  - `Discovery`: finding, designing or optimising candidates (e.g. a computational pipeline that designs a ligand, then tests it in organoids).
  - `Preclinical dev`: IND-enabling PK/tox for a named development candidate.
  - `Clinical dev`: informs a trial, a clinical dose or patients.
  - `Retrospective`: known or approved drugs, with model predictions benchmarked against existing clinical or in vivo data. Examples: a PBPK plus patient-derived-spheroid precision-dosing proof of concept for doxorubicin; a placenta MPS plus PBPK compared with clinical pregnancy PK; a PK-organoid framework comparing clinical HIPEC regimens; a hepatic spheroid array whose predicted clearances are compared with observed human clearance.
  - Never use the old terms (Discovery default, Phase 2/3, FIH, IND-enabling, Lead optimization, Regulatory review).
- `drug_modality`: from the dictionary list. `Other` covers PROTACs and other degraders. Use `NA` when no drug is tested, including radiotherapy-only studies.
- `therapeutic_area`: only when the paper has a disease focus. Leave it **blank** otherwise. Don't use "Agnostic", and don't guess an area from a cell line or organ.
- `cou`: the question or decision the NAM informs, written as `<category>: <statement>`. The categories are `PK/exposure`, `Efficacy`, `Safety - acute`, `Safety - chronic`, `Target/mechanism`, `Dose selection`, `Policy/Framework` and `Other`. Pick the category the paper's headline result sits in, not every category it touches. Write the statement in the paper's own terms, as one clause naming what is predicted and for what decision: "PK/exposure: predict human oral bioavailability of CYP3A substrates from a gut/liver MPS", not "PK modelling". For a paper on the 3Rs route, say what the model stands in for: "Efficacy: rank chemoradiotherapy regimens in patient-derived pancreatic organoids in place of a xenograft study". Clear any older provisional text ("provisional, derived from abstract").
- `three_rs_impact`: `Replace` where the work stands in for an animal study - every Include on the 3Rs route, and many on the endpoint route; `Reduce` where it lowers animal numbers without removing the study; `Refine` where it lessens severity; `None` where the paper claims none; `Not discussed` where it says nothing and no substitution is evident. Judge what the work does, not only what the authors claim: a paper that never mentions the 3Rs can still be `Replace`. Several values may be combined with "; ".

**Excludes**
- `development_stage` = `NA`. `drug_modality` = `NA`. Leave `cou` and `three_rs_impact` **blank**: both describe how an included NAM is used.
- Still fill `nam_category`, `nam_sub_category` and `organ_system` when they are obvious. Use `In vitro` for `nam_category` when the paper has a complex in vitro system but no qualifying model, `Hybrid (in vitro + in silico)` when a model exists but the paper fails on another criterion, and `NA` when there is no NAM at all (reviews, commentaries, formulation-only work).
- `therapeutic_area` may stay when the disease focus is clear.

## Reviewed examples (calibration)

| Paper (short) | Decision | Key values |
|---|---|---|
| Kidney tubuloid sodium transport model | Include | Exploratory; Small molecule; Organoid; Other in silico; Kidney. **Passes (c), and shows how to test it:** the in silico tubuloid is the authors' published *human nephron* model reparameterised by fitting the tubuloid's measured sodium transport under bumetanide, thiazide and amiloride, and the resulting relative diuretic potencies are compared with sodium-excretion efficiencies from clinical trials. The model's frame is the human organ and the in vitro data calibrate it |
| Organizer/robonizer multi-organ chips (CFD) | Exclude: Design of MPS model (CFD) | NA; Organ-on-chip; Other in silico; Multi-organ |
| Liver organoids for hepatotoxicity | Include | Exploratory; Small molecule; Organoid; MPS; PBPK; Multi-organ; I&I |
| miRNAs in Fabry disease | Exclude: In vitro only | NA; nam_category NA |
| Pancreatic tumour organoid carrying-capacity model | Include | Exploratory; Small molecule; Organoid; Other in silico; Tumor; Pancreas; Oncology. **The worked example of the 3Rs route:** a logistic/Gompertz model fitted to patient-derived organoid diameters, with no clinical comparator. It is in because carrying capacity and therapy response are what a xenograft study measures |
| siEphA2 LNP + Abraxane, 3D co-culture + in vivo + model | Exclude: In vivo data | NA; Spheroid/3D; Other in silico |
| Doxorubicin precision dosing, sarcoma spheroids + PBPK | Include | Retrospective; Small molecule; Spheroid/3D culture; PBPK; Tumor; Oncology |
| KCa2.3 pacemaker cells in glioblastoma | Include | Exploratory; modality NA; Spheroid/3D; Other in silico; Brain/CNS; Tumor; Oncology. In silico channel modelling plus a drug effect on tumour burden in human brain spheroids, standing in for a xenograft efficacy study: the 3Rs route, even though the model's own output is mechanism in the culture |
| Inhaled ASO aerosol-cell delivery, burst-like PK | Include | Exploratory; Oligonucleotide; Other in vitro; Other in silico; Liver; Lung; TA blank |
| EGF-mimetic ligand computational pipeline | Exclude: In vitro only | nam_category In vitro; Organoid; Spheroid/3D culture; Tumor; Oncology. It fails on (b), not (c): fragment-based design and predicted affinity are virtual screening, which is not a model of the system, so neither route is reached |
| PK-PDO framework, oxaliplatin HIPEC | Include | Retrospective; Small molecule; Organoid (+ model term); Tumor; Oncology |
| Placenta MPS, environmental metals | Exclude: NGRA | NA; MPS; Other in silico; Placenta |
| ESTP/STP forum on NAMs | Exclude: Forum/workshop report | NA |
| Placenta microfluidic device + PBPK, pregnancy PK | Include | Retrospective; Small molecule; MPS; PBPK; Placenta; Vasculature; TA blank |
| NAMs in food safety survey | Exclude: food safety | NA |
| FDA roadmap to reducing animal testing | Exclude: Review/Perspective | NA |
| AI-integrated alternatives review; organoids in cancer review | Exclude: Review | NA |
| QIVIVE for chemical risk assessment | Exclude: NOT drug | NA |
| Liver-chip CYP3A4 DDI net effect vs clinical PBPK reference | Include | Retrospective; Small molecule; Organ-on-chip; PBPK; Liver; TA blank |
| Hepatic spheroid array clearance, small molecules + PROTACs | Include | Retrospective; Small molecule; Other; Spheroid/3D culture; Other in silico; Liver |
| Rectal cancer spheroids + cellular Potts/TOPAS/kinetic radiobiology model | Include | Exploratory; modality NA; Spheroid/3D culture; Other in silico; Tumor; Intestine; Oncology. It predicts the spheroid's own survival curve, so it fails the endpoint route, but radiation response of a human tumour 3D culture under a clinical schedule is a 3Rs substitution |
| AC-T deconstruction, breast PDOs + potency vs free Cmax (PCE) | Include | Retrospective; Small molecule; Organoid; Other in silico; Tumor; Oncology |
| Curcumin/leptin breast cancer, 3D spheroids + network pharmacology and docking | Exclude: In vitro only | NA; In vitro; Spheroid/3D culture; Tumor; Oncology |
| Forebrain organoids, RNA-seq and GSEA only | Exclude: In vitro only | NA; In vitro; Organoid; Brain/CNS; Neuroscience |
| Glioblastoma-on-chip + in silico flow and oxygen to optimise the device | Exclude: Design of MPS model (CFD) | NA; Hybrid; Organ-on-chip; Other in silico; Brain/CNS; Tumor |
| Gut-brain microfluidic chip, rat colonic cells and rat-hybrid neurons, COMSOL transport | Exclude: Design of MPS model (CFD); Not human-relevant system | NA; Hybrid; Organ-on-chip; Other in silico; Intestine; Brain/CNS |
| NRG-1 cardiomyocyte PLSR and logic network model, neonatal rat CM + iPSC-CM monolayer | Exclude: Not human-relevant system | NA; Hybrid; Other in vitro; Other in silico; Heart |
| Alginate prednisolone "spheroid" beads + GastroPlus absorption | Exclude: Not human-relevant system | NA; nam_category NA; Intestine |
| LLM synergy pipeline + oxygenated prostate spheroids | Exclude: ML/AI only | NA; Hybrid; Spheroid/3D culture; ML/AI; Tumor; Oncology |
| Perturbation-proteomics AI virtual cell model, patient organoids | Exclude: ML/AI only | NA; Hybrid; Organoid; ML/AI; Tumor; Oncology |
| iPSC kidney-liver chip, ifosfamide bioactivation, no model | Exclude: In vitro only | NA; In vitro; Organ-on-chip; Spheroid/3D culture; Kidney; Liver |
| SKP2 humanized mice + organoids from those mice | Exclude: In vivo data | NA; In vitro; Organoid; Tumor; Oncology |
| hiPSC-CM ionic model with Markovian I_CaL, Timothy syndrome | Include | Exploratory; Small molecule; Other in vitro; Other in silico; Heart; Cardiovascular. Calibrated on the culture's own recordings, so no clinical dose or risk comes out of it, but it stands in for rodent or dog cardiac electrophysiology. The hERG action-potential model below is in on the endpoint route instead, yielding a proarrhythmic point of departure |
| Duodenum microtissue, measured Papp vs known human %F | Include | Retrospective; Small molecule; Other in vitro; Other in silico; Intestine |
| BBB spheroid MPS, anti-TfR mAb Km fits + in vitro-in vivo correlation | Include | Discovery; Biologic (mAb/protein); MPS; Other in silico; Brain/CNS; Vasculature |
| Liver-chip hepatic clearance of 15 drugs, IVIVC | Include | Retrospective; Small molecule; Organ-on-chip; Other in silico; Liver |
| Intestinal organoid QST + PBPK vs clinical diarrhoea incidence | Include | Retrospective; Small molecule; Organoid; QST; PBPK; Intestine; Oncology |
| TCB first-in-human strategy: tumour organoids + Emax/EC50 PKPD to MABEL dose | Include | Preclinical dev; Biologic (mAb/protein); Organoid; Organ-on-chip; PK/PD; Multi-organ; Tumor; Oncology |
| Liver-heart MPS, terfenadine, "time-resolved PK-PD" in the title | Exclude: In vitro only | The full text states PK-PD means the temporal association, not quantitative modelling. A title claiming PK-PD, micro PK-PD or IVIVE is not evidence of a model |
| Canine bladder-cancer organoids + Hill/Bayesian chemoradiation model | Exclude: Not human-relevant system | Animal-derived organoids, however human-relevant the comparative-oncology framing |
| predicTox database: iPSC-CM signatures + FAERS risk, third-party model code | Exclude: In vitro only | A data resource that hosts someone else's model is not a modelling study |
| QSP model + MET-aberrant NSCLC organoids, virtual clinical trials | Include | Clinical dev; Small molecule; Organoid; QSP; Lung; Tumor; Oncology |
| Gut/liver MPS + mechanistic model estimating midazolam oral bioavailability | Include | Retrospective; Small molecule; MPS; Other in silico; Intestine; Liver |
| Duodenum chip as surrogate for human Peff, with PBPK | Include | Retrospective; Small molecule; Organ-on-chip; PBPK; Intestine |
| Lymphatics-on-chip ranking mAbs for subcutaneous bioavailability | Include | Retrospective; Biologic (mAb/protein); Organ-on-chip; Other in silico; Vasculature |
| Malaria-on-a-chip + in vitro population PK/PD linked to clinical PK | Include | Retrospective; Small molecule; Organ-on-chip; PK/PD; Multi-organ; Liver; Infectious disease |
| hERG action-potential model + 3D hiPSC-CM microtissues, benchmark-dose POD | Include | Exploratory; Small molecule; Other in vitro; Other in silico; Heart; Cardiovascular |
| Salmonella colonisation model in 4T1 murine spheroids | Exclude: Not human-relevant system | A real model, but the spheroids are murine |
| Formulation release-kinetics fits (Higuchi, Korsmeyer-Peppas) beside a spheroid assay | Exclude: In vitro only | The model describes the dosage form, not the system's response |
| Genetic algorithm shaping virtual spheroid morphologies; Monte Carlo alpha-dosimetry on a computationally generated spheroid; a PhysiCell simulation-control add-on | Exclude: No in vitro input | nam_category NA; Other in silico |
| Reaction-diffusion model of bacterial colonisation fitted to 4T1 murine spheroids | Exclude: Not human-relevant system | Use the species label alone. The modelling would have qualified on the 3Rs route had the spheroids been human - bacterial tumour therapy is otherwise tested in mice - so `In vitro only` is not a second label here |
| COMSOL multiphysics Gompertz + nutrient-diffusion model of BT-474 spheroids | Include | Exploratory; modality NA; Spheroid/3D culture; Other in silico; Tumor; Oncology. Growth of a human tumour 3D culture, on the 3Rs route |
| PDTO logistic-ODE forecasting of chemo and radio response | Include | Exploratory; Small molecule; Organoid; Other in silico; Tumor; Pancreas; Oncology. Fits organoid diameter over time with no clinical comparator, and is in on the 3Rs route |
| LDAcoop non-linear clonogenic population dynamics | Exclude: In vitro only | An assay-analysis and normalisation method. The 3Rs route does not reach it: clonogenic assays are already in vitro, so no animal experiment is displaced |
| PXR/CYP induction ODE fitted to 3D primary hepatocyte spheroids | Include | Exploratory; Small molecule; Spheroid/3D culture; Other in silico; Liver. The output is rate constants for the spheroid, with no human exposure or DDI prediction, but enzyme induction in human hepatocyte spheroids stands in for a rodent induction study |
| Evolutionary game-theory model + ER+ organoids, disulfiram double-bind | Include | Exploratory; Small molecule; Organoid; Other in silico; Tumor; Oncology. Scheduling predicted for the culture rather than for patients, and in on the 3Rs route: resistance evolution is otherwise studied in mice |
| COMSOL drug transport within 3D microtissues, paclitaxel | Include | Exploratory; Small molecule; Spheroid/3D culture; Other in silico; Tumor; Oncology. IVIVE is named as motivation only, so the endpoint route fails, but tumour drug penetration is otherwise measured in xenografts |
| Patient-derived organoid sensitivity scored sensitive/resistant against CR/PR/SD/PD outcomes | Exclude: In vitro only | A categorical concordance table is not the quantitative link. Contrast the pancreatic CRC-organoid paper below, which regresses organoid IC50 against measured tumour-size change and reports an ROC AUC: that is an Include |
| Pancreatic CRC organoids, IC50 regressed on patient tumour-size change with ROC AUC | Include | Retrospective; Small molecule; Organoid; Other in silico; Tumor; Pancreas; Oncology. A regression against a continuous clinical measure passes, where a responder/non-responder tally does not |
| Spheroid radiation-survival model fitted entirely to published spheroid and single-cell data | Exclude: No in vitro input | nam_category NA. The system is human and the modelling is translational in form, but the paper cultured nothing: every dataset is from the literature. Check this before charting any modelling-led paper as an Include |
| Intestinal ADME characterisation: enteroid or chip permeability and first-pass metabolism, no human comparator | Exclude: In vitro only | Measuring Papp and metabolism, even with human Peff reference compounds as assay controls, is characterisation. The Include needs a regression against human fraction absorbed or a PK model, as in the duodenum-microtissue and bioprinted-intestine rows above |
| Hybrid MPS: skeletal-muscle chip + in silico insulin-glucose controller | Include | Exploratory; Biologic (mAb/protein); Organ-on-chip; Other in silico; Multi-organ; Metabolic. The in silico side is an ODE network for pancreas, muscle, vessels and liver acting as a virtual body around the real chip, so its output is a systemic insulin-glucose response. Passes (c) despite having no clinical benchmark |

When a new paper resembles one of these, follow the example.

## Delivering a batch

1. Write the values into `2_ref-selected/4_review.csv` as described above, then regenerate `2_ref-selected/5_final_included.csv` from it. Don't commit or push; the reviewer decides what goes to GitHub.
2. In chat, give one short table of the rows screened: identifier, short title, decision or exclusion reason, stage and confidence. For a batch of more than about 15, table the includes only and give counts by exclusion reason for the rest. Then list the rows worth a second look, one line each on what to check and why: judgement calls between two labels, abstract-only rows where the deciding fact was missing, papers with a strong system but no model, and anything where the WG's rules don't settle the case.
3. Append any new full-text requests to `1_ref-log/fulltext/fulltext_requests.txt`, and any new criteria questions to `1_ref-log/wg_scope_questions.txt`, as described above. Say how many were added to each and the running totals.
4. Say plainly that every row is marked `Claude skill` in `verified_by` and needs a WG member to check it and put their own name there.
5. When the user corrects a decision, fix the row, and add the correction to this skill as a rule or a new calibration example so later runs follow it. If a correction applies to rows screened earlier, go back and fix those too.
