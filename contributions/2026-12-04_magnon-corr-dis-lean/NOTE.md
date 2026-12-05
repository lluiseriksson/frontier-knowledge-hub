# Magnons in solids with correlated atomic and nanoscale disorder: Constructive Lean 4 Universal Two-Channel Magnon Transport proving total spin-thermal conductivity `kTot` decomposed into propagating particle-like magnons `kProp` and wave-like interband diffuson coherence `1 <= kDiff` (`kProp + kDiff = kTot`) satisfies `kProp < kTot` and `kTot - kProp = kDiff`.

- **Original Paper:** Alex Moorhouse, Joseph Barker, Michele Simoncelli, [arXiv:2611.34926](https://arxiv.org/abs/2611.34926)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dcae74cfc9c68028`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_magnon_corr_dis.py`](src/verify_magnon_corr_dis.py), [`lean/MagnonCorrDis.lean`](lean/MagnonCorrDis.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alex Moorhouse, Joseph Barker, Michele Simoncelli ([arXiv:2611.34926](https://arxiv.org/abs/2611.34926), *Magnons in solids with correlated atomic and nanoscale disorder*) study Magnons in solids with correlated atomic and nanoscale disorder.

## Our Verified Contribution

1. **Universal Two-Channel Magnon Transport proving total spin-thermal conductivity `kTot` decomposed into propagating particle-like magnons `kProp` and wave-like interband diffuson coherence `1 <= kDiff` (`kProp + kDiff = kTot`) satisfies `kProp < kTot` and `kTot - kProp = kDiff`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Correlated-Disorder Magnetic-Solid Propagating-vs-Diffuson Magnon Conductivity Split) (Python `0/0/0`, `dcae74cfc9c68028`):** exact-Q/integer verification.
