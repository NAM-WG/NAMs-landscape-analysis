# Scoping Review Protocol: Quantitative Pharmacology as the Translation Layer for Complex In Vitro NAMs

**Working group:** ISoP QSP SIG – New Approach Methodologies (NAMs) & Quantitative Pharmacology WG
**Version:** 0.1 (DRAFT for WG review) · 2026-11-25
**Status:** Not yet registered. Target: OSF Registries (Generalized Systematic Review Registration / scoping review template) before screening starts.
**Reporting standard:** PRISMA-ScR (Tricco et al., 2018); conducted following JBI scoping review guidance (Peters et al., JBI Manual for Evidence Synthesis).
**Primary output file:** `References_Log/NAM_WG_landscape_literature_log.csv` (the data-charting table; see Section 7)

> Items marked **[DECIDE]** need a WG decision before registration.

---

**AI-use statement:** This protocol was drafted with the assistance of Claude Opus 5.5 (Anthropic) and was iteratively reviewed and edited by the human authors, who take full responsibility for its content.

## 1. Background and rationale

Human-relevant in vitro NAMs (microphysiological systems, organ-on-chip, organoids, spheroids, iPSC-derived systems) are being used more and more in drug development. Regulators now expect sponsors to justify them: FDA's March 2026 draft guidance on NAMs sets out four validation principles (context of use, human biological relevance, technical characterization, fit-for-purpose), and ICH M15 sets out general principles for model credibility in MIDD. In vitro readouts don't predict human outcomes on their own. A quantitative model (IVIVE, PBPK, QSP/QST, PK/PD or ML) is usually needed to turn data from an in vitro system into human exposure, efficacy or safety predictions.

Existing reviews cover parts of this space. Soheili et al. (2026) systematically reviewed MPS combined with computational models. Rowland Yeo & van der Graaf (2026) made the case for PBPK and QSP as regulatory-grade NAMs. No review has yet mapped, across platforms and contexts of use, (a) *how* the translation from in vitro to human is done, (b) what credibility evidence supports it, and (c) which development and regulatory decisions these approaches have already informed. A scoping review fits this aim, which is to map the extent, range and nature of the evidence and identify gaps.

## 2. Objectives and review questions

**Objective:** Map published applications in which data from complex in vitro NAMs are integrated with quantitative pharmacology models to predict in vivo or human outcomes in drug development, and characterize their contexts of use, translation methods, credibility evidence and decision impact.

**Review questions**

- **RQ1:** For which contexts of use (PK/exposure, efficacy, acute and chronic safety, dose selection, target/mechanism), organ systems, therapeutic areas and drug modalities have complex in vitro NAM data been combined with quantitative models?
- **RQ2:** Which in vitro platforms and model types are used, and in which combinations?
- **RQ3:** What translation methods carry in vitro readouts to in vivo or human predictions (e.g., direct scaling, IVIVE, PBPK-linked exposure matching, QSP/QST calibration, ML)?
- **RQ4:** What credibility evidence is reported (comparison with clinical, animal or other in vitro data; number of compounds; performance metrics; uncertainty or sensitivity analysis; formal frameworks), and which FDA NAM principles and ICH M15 elements does it address?
- **RQ5:** At what development stage were these approaches applied, and did they inform a prospective decision or regulatory interaction?
- **RQ6:** What 3Rs impact (replace, reduce, refine) is claimed or shown?
- **RQ7:** Where are the main evidence gaps?

## 3. Eligibility criteria (Population–Concept–Context)

| Element | Include | Exclude |
| --- | --- | --- |
| **Population (in vitro system)** | Human (or human-relevant) complex in vitro systems: MPS, organ-on-chip, organoids (including patient-derived), spheroids/3D cultures, perfused/co-culture systems, iPSC-derived tissues | Cell-free assays alone |
| **Concept (quantitative model)** | A mathematical or computational model that uses data from the in vitro system to make a quantitative prediction for in vivo or human (PK, PD, efficacy, toxicity, dose): IVIVE, PBPK, QSP, QST, PK/PD, mechanistic tumor/tissue models, ML/AI, hybrid ML-mechanistic | Purely descriptive in vitro statistics (e.g., IC50 only) with no translation step; models with no in vitro input; models developed mainly with in vivo animal study data |
| **Context** | Pharmaceutical drug discovery, development or regulatory evaluation (small molecules, biologics, ADCs, oligonucleotides, cell/gene therapies, peptides) | Environmental chemical, food, cosmetic or industrial chemical risk assessment (NGRA) |
| **Standard 2D systems** | Included only when coupled to a model **and** a complex system, or as a comparator | — |
| **Study type** | Primary research (experimental, computational or both) | Reviews, perspectives and guidance (charted as context references, not counted in the evidence map; Section 7); conference abstracts; preprints |
| **Dates and language** | 1 Jan 2010 to the search date; English | Non-English |

## 4. Information sources

**Bibliographic databases**

- PubMed/MEDLINE
- Embase (Elsevier) **[DECIDE: subject to institutional access]**
- Scopus or Web of Science Core Collection

**Grey literature and other sources**

- FDA: NAMs Database of Use Case Examples; CDER Streamlined Nonclinical Studies and Acceptable NAMs table; ISTAND and DDT qualification listings; relevant review documents (Drugs@FDA)
- EMA: qualification opinions for novel methodologies; 3Rs working party outputs
- ICCVAM reports; IQ MPS Affiliate publications; Critical Path Institute
- Backward and forward citation searching (snowballing) of all included studies and of key reviews (Soheili 2026; Rowland Yeo & van der Graaf 2026; Balmus 2026)
- WG-member nominations (recorded with `source = Member nomination`)

Records from all sources go through the same screening and charting steps. The PRISMA-ScR flow reports database records and records from other sources separately, as the template requires.

## 5. Search strategy

### 5.1 Draft PubMed strategy (v0.1)

Three concept blocks combined with AND:

```
#1 Platform
("Organoids"[MeSH] OR organoid*[tiab] OR "Lab-On-A-Chip Devices"[MeSH] OR "Microphysiological Systems"[MeSH]
 OR "organ-on-a-chip"[tiab] OR "organ on chip"[tiab] OR "organs-on-chips"[tiab] OR "organ-chip*"[tiab]
 OR microphysiolog*[tiab] OR "tissue chip*"[tiab] OR "Spheroids, Cellular"[MeSH] OR spheroid*[tiab]
 OR "3D culture*"[tiab] OR "three-dimensional culture*"[tiab] OR "iPSC-derived"[tiab]
 OR "new approach methodolog*"[tiab])

#2 Quantitative model
("physiologically based"[tiab] OR PBPK[tiab] OR "quantitative systems pharmacology"[tiab]
 OR "quantitative systems toxicology"[tiab] OR "Models, Biological"[MeSH] OR "pharmacokinetic-pharmacodynamic"[tiab]
 OR "PK/PD"[tiab] OR PKPD[tiab] OR "in vitro-in vivo extrapolation"[tiab] OR "in vitro to in vivo"[tiab] OR IVIVE[tiab]
 OR "mechanistic model*"[tiab] OR "mathematical model*"[tiab] OR "computational model*"[tiab]
 OR "Machine Learning"[MeSH] OR "machine learning"[tiab] OR "digital twin*"[tiab])

#3 Drug context
(drug*[tiab] OR pharmac*[tiab] OR toxicit*[tiab] OR dose[tiab] OR dosing[tiab] OR clearance[tiab]
 OR efficacy[tiab] OR "Pharmacokinetics"[MeSH] OR "Drug Evaluation, Preclinical"[MeSH])

#4 = #1 AND #2 AND #3 AND ("2010/01/01"[dp] : "3000"[dp]) AND English[la]
```

### 5.2 Validation and execution

- Tune the strategy until it retrieves **≥ 90%** of a seed set: the in vitro + model studies already in the literature log (`source = Seed`, `nam_category` Hybrid) plus about 10 further known-relevant studies nominated by the WG. Record each iteration and the reason for any missed seed paper in `search/search_log.csv`.
- Translate the final PubMed strategy for Embase (Emtree, `/exp`, `:ti,ab,kw`) and Scopus (`TITLE-ABS-KEY`), and save each version verbatim in `search/strings/`.
- Run all databases within one week. Record the date, interface, string version and hit count per database in `search/search_log.csv`, and save the raw exports (RIS) in `search/exports/`.
- Re-run the search before submission. Screen new records the same way and report them separately in the PRISMA flow.

## 6. Evidence selection

- Deduplicate all records, then screen in two stages (title/abstract, then full text). Two independent reviewers screen every record. A third reviewer resolves conflicts.
- Before screening, all reviewers calibrate on a common sample of records until agreement is acceptable (Cohen's κ ≥ 0.7).
- Record one exclusion reason for each full-text exclusion.
- AI tools may be used to prioritize or pre-screen records. A human makes every final decision, and any use is reported in the manuscript.
- The existing literature log entries are re-screened against Section 3 in the same way.

## 7. Data charting

- The literature log (`References_Log/NAM_WG_landscape_literature_log.csv`) is the charting table: one row per included report.
- Fields and allowed values are defined in `References_Log/NAM_WG_landscape_data_dictionary.csv`.
- One member charts each row, and a second member verifies it against the full text. Only verified rows are analyzed.
- Primary studies form the evidence base. Reviews, guidance and workshop reports are kept as context references and are not counted in the evidence map.

## 8. Synthesis and presentation

- PRISMA-ScR flow diagram.
- Descriptive counts and an evidence map by context of use, in vitro platform and model type.
- Summary of translation methods, decision impact and the credibility evidence reported, mapped to the FDA NAM principles and ICH M15. Consistent with scoping review methods, there is no formal risk-of-bias assessment.
- Narrative synthesis of evidence gaps and research priorities.

Deviations from this protocol will be reported in the manuscript.
