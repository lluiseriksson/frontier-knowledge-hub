# Beyond Artifact Fidelity: Measuring Epistemic Drift in LLM-Assisted Digital Forensics: Constructive Lean 4 Universal Forensic Epistemic-Drift Partition proving artifact-faithful reports `nFid = nSound + nDrift` inside `nFid + nErr = nTot` enforce `nSound < nFid` whenever `1 <= nDrift` and `nSound + nDrift + nErr = nTot`

- **Original Paper:** Damodar Dhital, Himal Aryal, Abishek Pokhrel, Mukesh Mani Tripathi, [arXiv:2612.04853](https://arxiv.org/abs/2612.04853)
- **Date (UTC):** 2026-12-04T18:59:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b286cbaebc5d8d3e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_epist_drift_for.py`](src/verify_epist_drift_for.py), [`lean/EpistDriftFor.lean`](lean/EpistDriftFor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Damodar Dhital, Himal Aryal, Abishek Pokhrel, Mukesh Mani Tripathi ([arXiv:2612.04853](https://arxiv.org/abs/2612.04853), *Beyond Artifact Fidelity: Measuring Epistemic Drift in LLM-Assisted Digital Forensics*) study Beyond Artifact Fidelity: Measuring Epistemic Drift in LLM-Assisted Digital Forensics.

## Our Verified Contribution

1. **Universal Forensic Epistemic-Drift Partition proving artifact-faithful reports `nFid = nSound + nDrift` inside `nFid + nErr = nTot` enforce `nSound < nFid` whenever `1 <= nDrift` and `nSound + nDrift + nErr = nTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Digital Forensics Artifact-Fidelity vs Epistemic-Drift Decomposition) (Python `0/0/0`, `b286cbaebc5d8d3e`):** exact-Q/integer verification.
