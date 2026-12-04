# Sweep #5059 — Dynamic Prediction of Diagnostic Success for Formative Triage in AI-simulated Patient Encounters: Constructive Lean 4 Universal Triage-Sensitivity Conservation proving correctly triaged encounters `nTp` plus missed high-risk encounters `nFn` (`nTp + nFn = nPos`) satisfy `nTp <= nPos ∧ nPos - nTp = nFn` (`arXiv:2612.05076`)

- **Date (UTC):** 2026-12-04T19:00:07Z
- **Original author(s):** Xinyu Li, Zijian Li, Mengyu Xia, Luzhen Tang, Jiaqi Xu, Kaixun Yang, Naping Chen, Changmin Lin, Danijela Gašević, Dragan Gašević, Yizhou Fan ([arXiv:2612.05076](https://arxiv.org/abs/2612.05076))
- **Contribution:** `contributions/2026-12-04_form-triage-sim-lean` (#4913)
- **Verification:** Python `0/0/0` (`52744a31eda093bc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Triage-Sensitivity Conservation proving correctly triaged encounters `nTp` plus missed high-risk encounters `nFn` (`nTp + nFn = nPos`) satisfy `nTp <= nPos ∧ nPos - nTp = nFn` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Formative Clinical-Triage Diagnostic Recall Conservation Bound) (`0/0/0`):** exact arithmetic audit (`52744a31eda093bc`).
