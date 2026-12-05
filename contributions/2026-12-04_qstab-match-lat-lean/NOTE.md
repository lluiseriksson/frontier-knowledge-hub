# The lattice of worker-quasi-stable matchings under strong substitutability for firms: Constructive Lean 4 Universal Rural-Hospitals Market Partition proving matched workers `nM <= nW` and unmatched workers `nW - nM` conserve total labor pool `nM + (nW - nM) = nW`, achieving full employment (`nW - nM = 0`) iff `nM = nW`.

- **Original Paper:** Agustin G. Bonifacio, Noelia Juarez, Paola B. Manasero, [arXiv:2612.05955](https://arxiv.org/abs/2612.05955)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`efb1705c4f41cdc5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qstab_match_lat.py`](src/verify_qstab_match_lat.py), [`lean/QstabMatchLat.lean`](lean/QstabMatchLat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Agustin G. Bonifacio, Noelia Juarez, Paola B. Manasero ([arXiv:2612.05955](https://arxiv.org/abs/2612.05955), *The lattice of worker-quasi-stable matchings under strong substitutability for firms*) study The lattice of worker-quasi-stable matchings under strong substitutability for firms.

## Our Verified Contribution

1. **Universal Rural-Hospitals Market Partition proving matched workers `nM <= nW` and unmatched workers `nW - nM` conserve total labor pool `nM + (nW - nM) = nW`, achieving full employment (`nW - nM = 0`) iff `nM = nW`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Worker-Quasi-Stable Matching Market Matched-vs-Unmatched Worker Partition) (Python `0/0/0`, `efb1705c4f41cdc5`):** exact-Q/integer verification.
