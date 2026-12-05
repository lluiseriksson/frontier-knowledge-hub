# Universality of Entanglement Purification: Constructive Lean 4 Universal Purification Infidelity Contraction proving a purification round improving Bell fidelity `fIn < fOut <= scale` strictly decreases residual infidelity `scale - fOut < scale - fIn` by exact gain `(scale - fOut) + (fOut - fIn) = scale - fIn`.

- **Original Paper:** Allen Zang, Xinan Chen, Eric Chitambar, Martin Suchara, Tian Zhong, [arXiv:2612.06288](https://arxiv.org/abs/2612.06288)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`131a75c535e92763`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ent_purif_univ.py`](src/verify_ent_purif_univ.py), [`lean/EntPurifUniv.lean`](lean/EntPurifUniv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Allen Zang, Xinan Chen, Eric Chitambar, Martin Suchara, Tian Zhong ([arXiv:2612.06288](https://arxiv.org/abs/2612.06288), *Universality of Entanglement Purification*) study Universality of Entanglement Purification.

## Our Verified Contribution

1. **Universal Purification Infidelity Contraction proving a purification round improving Bell fidelity `fIn < fOut <= scale` strictly decreases residual infidelity `scale - fOut < scale - fIn` by exact gain `(scale - fOut) + (fOut - fIn) = scale - fIn`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Universal Entanglement-Purification Bell-Pair Fidelity-Gain Contraction) (Python `0/0/0`, `131a75c535e92763`):** exact-Q/integer verification.
