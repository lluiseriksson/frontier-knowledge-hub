# Improved Upper Bound for Acute Sets: Constructive Lean 4 3D Law-of-Cosines Equivalence, Zero-Axiom [] Sharp 5-Point R^3 Kernel & Hypercube Right-Angle Obstruction

- **Original Paper:** Balazs Gerencser & Viktor Harangi, [arXiv:2612.04183](https://arxiv.org/abs/2612.04183)
- **Date (UTC):** 2026-12-03T07:03:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0dbbb92a3962b757`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_acute_sets_bound.py`](src/verify_acute_sets_bound.py), [`lean/AcuteSetsBound.lean`](lean/AcuteSetsBound.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Balazs Gerencser and Viktor Harangi ([arXiv:2612.04183](https://arxiv.org/abs/2612.04183), *An improved upper bound for acute sets*) break the 60-year-old Danzer-Grunbaum `2^d - 1` upper bound for the largest cardinality of an acute set in `R^d` (`d >= 4`), proving `|S| <= 2^d * (1 - c / (d * log(d + 1)))` via a quantitative stability property of the Danzer-Grunbaum packing argument.

## Our Verified Contribution

1. **Universal 3D Law-of-Cosines Equivalence, Zero-Axiom `[]` Sharp 5-Point `Z^3` Acute-Set Kernel & `R^2`/Hypercube Obstructions (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal 3D polarization `2 * <p - q, r - q> = ||p - q||^2 + ||r - q||^2 - ||p - r||^2` and exact Pythagorean acute-angle equivalence; (b) **ZERO-AXIOM `[]`** kernel verification of ALL 30 angles of the explicit 5-point integer acute set `{(0,0,0), (6,0,0), (3,6,0), (3,2,3), (3,2,-3)} subset Z^3` attaining Danzer-Grunbaum's sharp 3D maximum `5`; and (c) `R^2` 4-point angle-sum pigeonhole (`4 * <90 < 360`, `3 * <90 < 360`) and hypercube right-angle obstruction `<(1,0,0), (0,1,0)> = 0`.
2. **Sharp `R^2`/`R^3`/`R^4` Exact Integer Acute-Set & Hypercube Right-Angle Audit (Python `0/0/0`):** Verifies all angles of sharp integer acute sets in `R^2` (3 pts), `R^3` (5 pts, 30 angles), and `R^4` (7 pts, 105 angles), plus hypercube orthogonality counts.
