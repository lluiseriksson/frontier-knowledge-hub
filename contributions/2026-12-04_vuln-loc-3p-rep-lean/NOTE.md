# An Empirical Study of Vulnerability Localization with Third-Party Reports: Constructive Lean 4 Universal Top-K Localization Deficit Bound proving nonzero unlocalized vulnerabilities `nMiss >= 1` under `nHit + nMiss = nVuln` enforce `nHit < nVuln`

- **Original Paper:** Mingsheng Cai, Joanna Cecilia da Silva Santos, Adriana Sejfia, [arXiv:2612.00291](https://arxiv.org/abs/2612.00291)
- **Date (UTC):** 2026-12-04T12:06:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f50f685f425abc73`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vuln_loc_3p_rep.py`](src/verify_vuln_loc_3p_rep.py), [`lean/VulnLoc3pRep.lean`](lean/VulnLoc3pRep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingsheng Cai, Joanna Cecilia da Silva Santos, Adriana Sejfia ([arXiv:2612.00291](https://arxiv.org/abs/2612.00291), *An Empirical Study of Vulnerability Localization with Third-Party Reports*) study An Empirical Study of Vulnerability Localization with Third-Party Reports.

## Our Verified Contribution

1. **Universal Top-K Localization Deficit Bound proving nonzero unlocalized vulnerabilities `nMiss >= 1` under `nHit + nMiss = nVuln` enforce `nHit < nVuln` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Third-Party Report Vulnerability Localization Recall Bound) (Python `0/0/0`, `f50f685f425abc73`):** exact-Q/integer verification.
