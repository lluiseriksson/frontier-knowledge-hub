# Evidence-Grounded Trajectory Diagnosis for Robot Harness Improvement: Constructive Lean 4 Universal Failure-Remediation Conservation proving resolving `k >= 1` (`k <= nPlan`) diagnosed planning faults strictly lowers total failures `nPerc + (nPlan - k) + nCtrl < nPerc + nPlan + nCtrl` by exact `k`

- **Original Paper:** Sida He, Lingxi Xie, Yunning Cao, Pengfei Chen, Kaiwen Duan, Jiannan Ge, Xinyue Huo, Jiacheng Shao, Qi Tian, [arXiv:2612.05648](https://arxiv.org/abs/2612.05648)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`435c0aa903b5a33d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_evid_traj_diag.py`](src/verify_evid_traj_diag.py), [`lean/EvidTrajDiag.lean`](lean/EvidTrajDiag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sida He, Lingxi Xie, Yunning Cao, Pengfei Chen, Kaiwen Duan, Jiannan Ge, Xinyue Huo, Jiacheng Shao, Qi Tian ([arXiv:2612.05648](https://arxiv.org/abs/2612.05648), *Evidence-Grounded Trajectory Diagnosis for Robot Harness Improvement*) study Evidence-Grounded Trajectory Diagnosis for Robot Harness Improvement.

## Our Verified Contribution

1. **Universal Failure-Remediation Conservation proving resolving `k >= 1` (`k <= nPlan`) diagnosed planning faults strictly lowers total failures `nPerc + (nPlan - k) + nCtrl < nPerc + nPlan + nCtrl` by exact `k` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Evidence-Grounded Robot Trajectory Failure-Attribution Conservation) (Python `0/0/0`, `435c0aa903b5a33d`):** exact-Q/integer verification.
