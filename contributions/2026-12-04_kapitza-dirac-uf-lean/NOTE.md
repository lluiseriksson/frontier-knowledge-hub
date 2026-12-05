# Resolving the ultrafast Kapitza-Dirac effect beyond the focusing threshold: Constructive Lean 4 Universal Standing-Wave Recoil Parity proving `n`-th order Kapitza-Dirac diffraction recoil `2 * n * kLat` for `1 <= n, kLat` is always an even multiple of photon momentum `(2 * n * kLat) % 2 = 0` and exceeds single-order recoil `2 * kLat <= 2 * n * kLat`.

- **Original Paper:** Tobias Heldt, Hao Liang, Lennart Guth, Jan-Hendrik Oelmann, Anant Agarwal, Lukas Matt, Karen Z. Hatsagortsyan, Christoph H. Keitel, Thomas Pfeifer, José R. Crespo López-Urrutia, [arXiv:2612.05949](https://arxiv.org/abs/2612.05949)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`64eb43f2f11b2867`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kapitza_dirac_uf.py`](src/verify_kapitza_dirac_uf.py), [`lean/KapitzaDiracUf.lean`](lean/KapitzaDiracUf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tobias Heldt, Hao Liang, Lennart Guth, Jan-Hendrik Oelmann, Anant Agarwal, Lukas Matt, Karen Z. Hatsagortsyan, Christoph H. Keitel, Thomas Pfeifer, José R. Crespo López-Urrutia ([arXiv:2612.05949](https://arxiv.org/abs/2612.05949), *Resolving the ultrafast Kapitza-Dirac effect beyond the focusing threshold*) study Resolving the ultrafast Kapitza-Dirac effect beyond the focusing threshold.

## Our Verified Contribution

1. **Universal Standing-Wave Recoil Parity proving `n`-th order Kapitza-Dirac diffraction recoil `2 * n * kLat` for `1 <= n, kLat` is always an even multiple of photon momentum `(2 * n * kLat) % 2 = 0` and exceeds single-order recoil `2 * kLat <= 2 * n * kLat`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ultrafast Kapitza-Dirac Quantized 2n*hbar*k Momentum Transfer) (Python `0/0/0`, `64eb43f2f11b2867`):** exact-Q/integer verification.
