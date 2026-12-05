# Nonequilibrium susceptibilities near ordering instabilities: transient short-range order, thermalization, and finite-size effects in correlated lattice systems: Constructive Lean 4 Universal Finite-Size Clearance Condition proving a transient correlation length `1 <= xi` strictly smaller than lattice linear size `l` (`xi < l`) leaves boundary clearance `1 ≤ l - xi`, `l - xi < l`, and `(l - xi) + xi = l`.

- **Original Paper:** Nathan Perruchoud, Maksymilian Środa, Philipp Werner, [arXiv:2611.41648](https://arxiv.org/abs/2611.41648)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`09dc935c94ab025d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_neq_susc_sro.py`](src/verify_neq_susc_sro.py), [`lean/NeqSuscSro.lean`](lean/NeqSuscSro.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nathan Perruchoud, Maksymilian Środa, Philipp Werner ([arXiv:2611.41648](https://arxiv.org/abs/2611.41648), *Nonequilibrium susceptibilities near ordering instabilities: transient short-range order, thermalization, and finite-size effects in correlated lattice systems*) study Nonequilibrium susceptibilities near ordering instabilities: transient short-range order, thermalization, and finite-size effects in correlated lattice systems.

## Our Verified Contribution

1. **Universal Finite-Size Clearance Condition proving a transient correlation length `1 <= xi` strictly smaller than lattice linear size `l` (`xi < l`) leaves boundary clearance `1 ≤ l - xi`, `l - xi < l`, and `(l - xi) + xi = l`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Correlated-Lattice Finite-Size vs Short-Range-Order Correlation-Length Bound) (Python `0/0/0`, `09dc935c94ab025d`):** exact-Q/integer verification.
