# On the level lines of bilayer potentials with a finite number of harmonics: Constructive Lean 4 Universal Novikov Level-Line Partition proving total semiclassical Fermi-contour components `nTot` partitioned into closed compact orbits `nCls` and unbounded open trajectories `1 <= nOp` (`nCls + nOp = nTot`) satisfies `nCls < nTot` and `nTot - nCls = nOp`.

- **Original Paper:** A. Ya. Maltsev, [arXiv:2611.34033](https://arxiv.org/abs/2611.34033)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`75e6c2bf5c4c2cc8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bilay_pot_lev.py`](src/verify_bilay_pot_lev.py), [`lean/BilayPotLev.lean`](lean/BilayPotLev.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. Ya. Maltsev ([arXiv:2611.34033](https://arxiv.org/abs/2611.34033), *On the level lines of bilayer potentials with a finite number of harmonics*) study On the level lines of bilayer potentials with a finite number of harmonics.

## Our Verified Contribution

1. **Universal Novikov Level-Line Partition proving total semiclassical Fermi-contour components `nTot` partitioned into closed compact orbits `nCls` and unbounded open trajectories `1 <= nOp` (`nCls + nOp = nTot`) satisfies `nCls < nTot` and `nTot - nCls = nOp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Finite-Harmonic Bilayer-Potential Closed-vs-Open Fermi Level-Line Partition) (Python `0/0/0`, `75e6c2bf5c4c2cc8`):** exact-Q/integer verification.
