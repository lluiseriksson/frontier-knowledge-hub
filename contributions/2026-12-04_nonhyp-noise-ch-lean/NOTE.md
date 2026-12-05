# What is non-hyperbolicity, that we should be mindful of it? Noise as a constituent of chaos: Constructive Lean 4 Universal Attractor Tangency-Hyperbolic Split proving partitioning `tot` sampled trajectory points into near-tangency non-hyperbolic zones `tang` and transverse hyperbolic zones `1 <= hyp` (`tang + hyp = tot`) yields `tang < tot` and `tot - tang = hyp`.

- **Original Paper:** Igor A. Khovanov, [arXiv:2611.41743](https://arxiv.org/abs/2611.41743)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eeecc53bd6d67653`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nonhyp_noise_ch.py`](src/verify_nonhyp_noise_ch.py), [`lean/NonhypNoiseCh.lean`](lean/NonhypNoiseCh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Igor A. Khovanov ([arXiv:2611.41743](https://arxiv.org/abs/2611.41743), *What is non-hyperbolicity, that we should be mindful of it? Noise as a constituent of chaos*) study What is non-hyperbolicity, that we should be mindful of it? Noise as a constituent of chaos.

## Our Verified Contribution

1. **Universal Attractor Tangency-Hyperbolic Split proving partitioning `tot` sampled trajectory points into near-tangency non-hyperbolic zones `tang` and transverse hyperbolic zones `1 <= hyp` (`tang + hyp = tot`) yields `tang < tot` and `tot - tang = hyp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Non-Hyperbolic Chaotic-Attractor Homoclinic-Tangency Partition Conservation) (Python `0/0/0`, `eeecc53bd6d67653`):** exact-Q/integer verification.
