# Dynamically Large Sets Under Non-Homogeneous Spectra Phi_{alpha,gamma}(n) = floor(alpha*n + gamma): Constructive Lean 4 Two-Gap Injectivity, Syndetic Gap Bound & Exact Beatty Partitions

- **Original Paper:** Arpita Ghosh, [arXiv:2612.04005](https://arxiv.org/abs/2612.04005)
- **Date (UTC):** 2026-12-03T05:43:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`befcf7c4ccaed973`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nonhomogeneous_spectra_beatty.py`](src/verify_nonhomogeneous_spectra_beatty.py), [`lean/NonhomogeneousSpectraBeatty.lean`](lean/NonhomogeneousSpectraBeatty.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Arpita Ghosh ([arXiv:2612.04005](https://arxiv.org/abs/2612.04005), *Dynamically Large Sets Under Non-homogeneous Spectra*) proves that non-homogeneous Beatty/spectrum maps `Phi_{alpha, gamma}(n) = floor(alpha*n + gamma)` (`alpha > 0, gamma in (0, 1)`) preserve dynamically central syndetic sets, sets of pointwise recurrence, and dynamically central piecewise syndetic sets.

## Our Verified Contribution

1. **Universal Non-Homogeneous Spectrum Two-Gap Injectivity, Syndetic Gap Preservation & Zero-Axiom `[]` Beatty Partitions (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively for ALL rational slopes `alpha = p/q >= 1` and shifts `gamma = r/q`: (a) exact Sturmian two-gap step law `floor(alpha) <= Phi(n + 1) - Phi(n) <= floor(alpha) + 1` and strict injectivity `Phi(n) < Phi(n + 1)` for every `n : Nat`; (b) explicit bounded-gap syndeticity transfer `Phi(n + B) - Phi(n) <= floor(alpha * B) + 1`; and (c) **ZERO-AXIOM `[]`** exact complementary Beatty prefix partitions for golden (`phi, phi^2`) and `sqrt(2)` (`sqrt(2), 2 + sqrt(2)`).
2. **24-Pair Non-Homogeneous Spectrum & 500-Integer Zero-Float `isqrt` Beatty Partition Audit (Python `0/0/0`):** Verifies two-gap injectivity and syndeticity across 24 `(alpha, gamma)` pairs (`200` steps each) and exact complementary partitions of `{1..500}` for golden (`309 + 191`) and `sqrt(2)` (`354 + 146`) Beatty sequences via integer `math.isqrt`.
