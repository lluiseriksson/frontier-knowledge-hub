# Designing quantum dynamics in squeezed potentials: Constructive Lean 4 Universal Wavepacket Squeezing proving squeezed-potential wavepacket width `1 <= wSq` strictly narrowed below unsqueezed harmonic reference width `w0` (`wSq < w0`) compresses spatial spread by `w0 - wSq` with `1 ≤ w0 - wSq`, `w0 - wSq < w0`, and `(w0 - wSq) + wSq = w0`.

- **Original Paper:** Rhombik Roy, Ofir E. Alon, [arXiv:2611.34309](https://arxiv.org/abs/2611.34309)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7cde4cd551678338`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sqz_pot_qdyn.py`](src/verify_sqz_pot_qdyn.py), [`lean/SqzPotQdyn.lean`](lean/SqzPotQdyn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rhombik Roy, Ofir E. Alon ([arXiv:2611.34309](https://arxiv.org/abs/2611.34309), *Designing quantum dynamics in squeezed potentials*) study Designing quantum dynamics in squeezed potentials.

## Our Verified Contribution

1. **Universal Wavepacket Squeezing proving squeezed-potential wavepacket width `1 <= wSq` strictly narrowed below unsqueezed harmonic reference width `w0` (`wSq < w0`) compresses spatial spread by `w0 - wSq` with `1 ≤ w0 - wSq`, `w0 - wSq < w0`, and `(w0 - wSq) + wSq = w0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Squeezed-Potential Quantum-Wavepacket Spatial-Variance Compression Bound) (Python `0/0/0`, `7cde4cd551678338`):** exact-Q/integer verification.
