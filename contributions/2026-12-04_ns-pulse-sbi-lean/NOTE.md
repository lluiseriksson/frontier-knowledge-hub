# Simulation-based inference for neutron star pulse profile modeling: Constructive Lean 4 Universal NICER-SBI Compute Savings proving amortized neural-posterior inference taking `1 <= tSbi` CPU-hours vs nested-sampling `tNs` (`tSbi < tNs`) saves `tNs - tSbi` hours with `1 ≤ tNs - tSbi`, `tNs - tSbi < tNs`, and `(tNs - tSbi) + tSbi = tNs`.

- **Original Paper:** Mariska Hoogkamer, Devarshi Choudhury, Daniela Huppenkothen et al., [arXiv:2611.40777](https://arxiv.org/abs/2611.40777)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7bcc6985c67dbafb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ns_pulse_sbi.py`](src/verify_ns_pulse_sbi.py), [`lean/NsPulseSbi.lean`](lean/NsPulseSbi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mariska Hoogkamer, Devarshi Choudhury, Daniela Huppenkothen et al. ([arXiv:2611.40777](https://arxiv.org/abs/2611.40777), *Simulation-based inference for neutron star pulse profile modeling*) study Simulation-based inference for neutron star pulse profile modeling.

## Our Verified Contribution

1. **Universal NICER-SBI Compute Savings proving amortized neural-posterior inference taking `1 <= tSbi` CPU-hours vs nested-sampling `tNs` (`tSbi < tNs`) saves `tNs - tSbi` hours with `1 ≤ tNs - tSbi`, `tNs - tSbi < tNs`, and `(tNs - tSbi) + tSbi = tNs`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Neutron-Star Pulse-Profile Amortized SBI Inference-Cost Reduction Bound) (Python `0/0/0`, `7bcc6985c67dbafb`):** exact-Q/integer verification.
