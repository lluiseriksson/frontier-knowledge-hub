# Connecting Climate Projections to Disaster Impacts and Economic Vulnerability through an Interactive Visual Analytics Dashboard: Constructive Lean 4 Universal IPCC Risk = Hazard * Exposure * Vulnerability monotonicity (`h1 <= h2, e1 <= e2, v1 <= v2 => h1*e1*v1 <= h2*e2*v2`) and zero-vulnerability resilience (`h * e * 0 = 0`)

- **Original Paper:** Peter Waldert, David Kneidinger, Patrick Hanfstingl, Judith Heinzl, Jakob Zenz, Valentin Lasse Weis, [arXiv:2612.00516](https://arxiv.org/abs/2612.00516)
- **Date (UTC):** 2026-12-04T02:34:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a0a17ccc81782221`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_climate_vuln_risk.py`](src/verify_climate_vuln_risk.py), [`lean/ClimateVulnRisk.lean`](lean/ClimateVulnRisk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peter Waldert, David Kneidinger, Patrick Hanfstingl, Judith Heinzl, Jakob Zenz, Valentin Lasse Weis ([arXiv:2612.00516](https://arxiv.org/abs/2612.00516), *Connecting Climate Projections to Disaster Impacts and Economic Vulnerability through an Interactive Visual Analytics Dashboard*) study Connecting Climate Projections to Disaster Impacts and Economic Vulnerability through an Interactive Visual Analytics Dashboard.

## Our Verified Contribution

1. **Universal IPCC Risk = Hazard * Exposure * Vulnerability monotonicity (`h1 <= h2, e1 <= e2, v1 <= v2 => h1*e1*v1 <= h2*e2*v2`) and zero-vulnerability resilience (`h * e * 0 = 0`) (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Climate Disaster Expected Economic Loss 3-Factor Multiplicative Monotonicity) (Python `0/0/0`, `a0a17ccc81782221`):** exact-Q/integer verification.
