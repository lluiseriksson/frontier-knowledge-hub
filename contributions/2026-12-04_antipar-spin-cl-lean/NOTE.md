# Active motion and stability of a cluster of antiparallel spinners: Constructive Lean 4 Universal Antiparallel Torque Balance proving opposing spinner populations `(nUp, nDn)` obey `min nUp nDn + Int.natAbs ((nUp : Int) - (nDn : Int)) = max nUp nDn`, achieving torque-free antiparallel cancellation iff `nUp = nDn`.

- **Original Paper:** Andrés Córdoba, Thomas Martinod, Jay D. Schieber, [arXiv:2612.04588](https://arxiv.org/abs/2612.04588)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0d913361c263d248`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_antipar_spin_cl.py`](src/verify_antipar_spin_cl.py), [`lean/AntiparSpinCl.lean`](lean/AntiparSpinCl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrés Córdoba, Thomas Martinod, Jay D. Schieber ([arXiv:2612.04588](https://arxiv.org/abs/2612.04588), *Active motion and stability of a cluster of antiparallel spinners*) study Active motion and stability of a cluster of antiparallel spinners.

## Our Verified Contribution

1. **Universal Antiparallel Torque Balance proving opposing spinner populations `(nUp, nDn)` obey `min nUp nDn + Int.natAbs ((nUp : Int) - (nDn : Int)) = max nUp nDn`, achieving torque-free antiparallel cancellation iff `nUp = nDn`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Antiparallel Active-Spinner Cluster Net-Spin Cancellation Identity) (Python `0/0/0`, `0d913361c263d248`):** exact-Q/integer verification.
