# Quadratic Integers in Collinear Fractal Connectedness Loci: Constructive Lean 4 Proofs of eq:lucas Cassini, eq:slopes Order Powers & eq:lower Valuation Bound

- **Original Paper:** Bernat Espigule, [arXiv:2612.00498](https://arxiv.org/abs/2612.00498)
- **Date (UTC):** 2026-12-03T00:52:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a996df00d6b2a4fb`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_collinear_fractal_lucas_cert.py`](src/verify_collinear_fractal_lucas_cert.py), [`lean/CollinearFractalLucasCert.lean`](lean/CollinearFractalLucasCert.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bernat Espigule ([arXiv:2612.00498](https://arxiv.org/abs/2612.00498), *Quadratic integers in the connectedness loci of collinear fractals*) proves Theorem `thm:certificate` (existence of non-vanishing recurrence orbits `s_{j+2} = a s_{j+1} - nu s_j` with `v_p(s_j) <= (j-1)e`) using Cassini's identity (`eq:lucas`), the quadratic-order power & slope-group identities (`eq:slopes`), and the valuation lower bound `v_p(U_j) >= (j-1)e/2` (`eq:lower`).

## Our Verified Contribution

1. **Constructive Proofs of `eq:lucas`, `eq:slopes`, and `eq:lower` (Lean 4):** Over ALL `a, nu : Int` and ALL `j : Nat`, proves Cassini's identity `U_{j+2} U_j - U_{j+1}^2 = -nu^j`, proves the exact quadratic-order power formula `x^{j+1} = -nu U_j + U_{j+1} x` in `Z[X]/(X^2 - a X + nu)`, proves both `eq:slopes` identities `(1+cx)(1+dx) = (1 - nu c d) + (c + d + a c d) x` and `beta((1+cx) x^{j+1}) = U_{j+1} + c U_{j+2}`, and proves `eq:lower` (`q | nu ∧ q | a^2 => q^j | U_{j+1}^2`) via a joint divisibility induction!
2. **32-Triple Exact `p`-adic Valuation & `J`-Predecessor Audit (Python `0/0/0`):** Audits `32` `(a, nu, p)` triples over `25` steps (covering both `2*alpha < e` and `2*alpha >= e`), confirming Cassini, `Z_{(p)}` slope inverses, `eq:lower`, and `186` `J`-predecessor exact valuation hits (`eq:predecessor`).
