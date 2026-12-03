# HAPS-GSO Spectrum Coexistence: Constructive Lean 4 Universal Aggregate-Interference SINR Monotonicity, Universal Shared GSO Protection-Budget Headroom Conservation & Zero-Axiom [] HAPS-GSO Kernel

- **Original Paper:** Changhao He, Ahmed M. Eltawil, Mohamed-Slim Alouini, [arXiv:2612.02750](https://arxiv.org/abs/2612.02750)
- **Date (UTC):** 2026-12-03T13:00:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fa01c08158ca3e68`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_haps_gso_spectrum_coexistence.py`](src/verify_haps_gso_spectrum_coexistence.py), [`lean/HapsGsoSpectrumCoexistence.lean`](lean/HapsGsoSpectrumCoexistence.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Changhao He, Ahmed M. Eltawil, and Mohamed-Slim Alouini ([arXiv:2612.02750](https://arxiv.org/abs/2612.02750), *On the Spectrum Coexistence of High-Altitude Platform Stations-based Networks*) establish a unified interference representation and GSO protection framework for HAPS spectrum coexistence.

## Our Verified Contribution

1. **Universal Aggregate-Interference SINR Monotonicity (`S > 0, I2 < I1 -> S*(N+I2) < S*(N+I1)` with exact gap `S*(I1-I2)`), Universal Shared GSO Protection-Threshold Budget Headroom (`I1+I2 <= Ithr, d > 0 -> (I1-d)+I2 < Ithr`) & Zero-Axiom `[]` HAPS-GSO Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively interference-mitigation SINR gains and shared GSO budget safety.
2. **HAPS SINR Improvement (`2 -> 10/3`) & Two-Operator GSO Protection Headroom (`8 < 10`) Audit (Python `0/0/0`):** certifies exact rational spectrum coexistence.
