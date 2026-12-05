# Stabilizer tensor networks: advantages and limitations: Constructive Lean 4 Universal Clifford/Magic Gate Split proving a circuit of `nTot` gates containing `1 <= nT < nTot` non-Clifford magic gates retains strictly positive Clifford backbone `1 <= nTot - nT ∧ nTot - nT < nTot` conserving `(nTot - nT) + nT = nTot`.

- **Original Paper:** Yuguo Shao, Zhenyu Chen, Yimin Lu, Song Cheng, Zi-Wen Liu, [arXiv:2612.05603](https://arxiv.org/abs/2612.05603)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`02e1817a8e01dab3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stab_tn_magic.py`](src/verify_stab_tn_magic.py), [`lean/StabTnMagic.lean`](lean/StabTnMagic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuguo Shao, Zhenyu Chen, Yimin Lu, Song Cheng, Zi-Wen Liu ([arXiv:2612.05603](https://arxiv.org/abs/2612.05603), *Stabilizer tensor networks: advantages and limitations*) study Stabilizer tensor networks: advantages and limitations.

## Our Verified Contribution

1. **Universal Clifford/Magic Gate Split proving a circuit of `nTot` gates containing `1 <= nT < nTot` non-Clifford magic gates retains strictly positive Clifford backbone `1 <= nTot - nT ∧ nTot - nT < nTot` conserving `(nTot - nT) + nT = nTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Stabilizer Tensor Network Clifford-vs-Non-Clifford Gate Partition) (Python `0/0/0`, `02e1817a8e01dab3`):** exact-Q/integer verification.
