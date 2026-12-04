# PerturbationCity: Privacy-Preserving Synthetic Video: Constructive Lean 4 Universal Sequential DP-Composition Bound proving that when `nFr` video frames each spend privacy budget `epsFr` within total cap `nFr * epsFr <= epsBud`, tightening per-frame epsilon `epsFr' <= epsFr` preserves `nFr * epsFr' <= epsBud`

- **Original Paper:** Mebae Ushida, Yoshihiro Matsuyama, Hiroaki Kikuchi, [arXiv:2612.05222](https://arxiv.org/abs/2612.05222)
- **Date (UTC):** 2026-12-04T19:00:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`89032331f6513ded`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_perturbcity_priv.py`](src/verify_perturbcity_priv.py), [`lean/PerturbcityPriv.lean`](lean/PerturbcityPriv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mebae Ushida, Yoshihiro Matsuyama, Hiroaki Kikuchi ([arXiv:2612.05222](https://arxiv.org/abs/2612.05222), *PerturbationCity: Privacy-Preserving Synthetic Video*) study PerturbationCity: Privacy-Preserving Synthetic Video.

## Our Verified Contribution

1. **Universal Sequential DP-Composition Bound proving that when `nFr` video frames each spend privacy budget `epsFr` within total cap `nFr * epsFr <= epsBud`, tightening per-frame epsilon `epsFr' <= epsFr` preserves `nFr * epsFr' <= epsBud` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PerturbationCity Privacy-Preserving Video Sequential Differential-Privacy Composition) (Python `0/0/0`, `89032331f6513ded`):** exact-Q/integer verification.
