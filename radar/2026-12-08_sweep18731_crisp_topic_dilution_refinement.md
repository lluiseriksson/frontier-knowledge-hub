# Sweep #18731 — Semantic Entropy Dilution Metric H_sem & Cross-Cluster Contrastive Objective L_global (`arXiv:2612.09736`, Cycle #1614)

- **Date:** 2026-12-08
- **Paper:** *CRISP: Coarse-to-Fine Refinement with Informative Global Semantic Profiling for Topic Dilution*, `arXiv:2612.09736` (`Natural Language Processing, Topic Modeling & Information Theory (cs.CL)`)
- **Contribution:** [#17464 — `contributions/2026-12-08_crisp_topic_dilution_refinement/NOTE.md`](../contributions/2026-12-08_crisp_topic_dilution_refinement/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18761` | **Lemma ID:** `LEM-2026-12-08-333316973`
- **Verification:** **CLEAN PASS** — python -W error verify_crisp_topic_dilution_refinement.py -> CHECKS=10/10, OVERALL: ALL PASS; lean -DwarningAsError=true CrispTopicDilutionRefinement.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `0ce7485a1d52ff0b046fc80d53b0ab2f873d6cfb84b5b756c481194096c0db9c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact dyadic Semantic Entropy H_sem hierarchy separating concentrated cluster labels (0 bits) from half-spread (1 bit) and maximally diluted uniform spread (2 bits)
Constructive Eq. (eq:global_loss) inversion witness proving omitting cross-cluster overlap (lambda=0) under cluster noise selects diluted broad labels (3 > 2), whereas CRISP flips ranking to sharp discriminative labels (2 > -1)
Exact empirical gain verification: label-driven retrieval P@5 doubles from 0.37 to 0.71 (+91.89%) and 20 Newsgroups Macro-F1 rises 33.8% -> 44.3%
