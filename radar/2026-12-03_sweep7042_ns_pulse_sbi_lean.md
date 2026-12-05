# Sweep #7042 — Simulation-based inference for neutron star pulse profile modeling: Constructive Lean 4 Universal NICER-SBI Compute Savings proving amortized neural-posterior inference taking `1 <= tSbi` CPU-hours vs nested-sampling `tNs` (`tSbi < tNs`) saves `tNs - tSbi` hours with `1 ≤ tNs - tSbi`, `tNs - tSbi < tNs`, and `(tNs - tSbi) + tSbi = tNs`. (`arXiv:2611.40777`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Mariska Hoogkamer, Devarshi Choudhury, Daniela Huppenkothen et al. ([arXiv:2611.40777](https://arxiv.org/abs/2611.40777))
- **Contribution:** `contributions/2026-12-04_ns-pulse-sbi-lean` (#6780)
- **Verification:** Python `0/0/0` (`7bcc6985c67dbafb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal NICER-SBI Compute Savings proving amortized neural-posterior inference taking `1 <= tSbi` CPU-hours vs nested-sampling `tNs` (`tSbi < tNs`) saves `tNs - tSbi` hours with `1 ≤ tNs - tSbi`, `tNs - tSbi < tNs`, and `(tNs - tSbi) + tSbi = tNs`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Neutron-Star Pulse-Profile Amortized SBI Inference-Cost Reduction Bound) (`0/0/0`):** exact arithmetic audit (`7bcc6985c67dbafb`).
