# Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters: Constructive Lean 4 Universal Triage-Sensitivity Conservation proving correctly triaged encounters `nTp` plus missed high-risk encounters `nFn` (`nTp + nFn = nPos`) satisfy `nTp <= nPos ∧ nPos - nTp = nFn`

- **Original Paper:** Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević, Yizhou Fan, [arXiv:2612.05076](https://arxiv.org/abs/2612.05076)
- **Date (UTC):** 2026-12-04T19:00:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`52744a31eda093bc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_form_triage_sim.py`](src/verify_form_triage_sim.py), [`lean/FormTriageSim.lean`](lean/FormTriageSim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević, Yizhou Fan ([arXiv:2612.05076](https://arxiv.org/abs/2612.05076), *Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters*) study Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters.

## Our Verified Contribution

1. **Universal Triage-Sensitivity Conservation proving correctly triaged encounters `nTp` plus missed high-risk encounters `nFn` (`nTp + nFn = nPos`) satisfy `nTp <= nPos ∧ nPos - nTp = nFn` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Formative Clinical-Triage Diagnostic Recall Conservation Bound) (Python `0/0/0`, `52744a31eda093bc`):** exact-Q/integer verification.
