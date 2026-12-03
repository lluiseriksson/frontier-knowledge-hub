# Flexibility & Makar-Limanov Invariant of Fiber Products: 100% Zero-Axiom Lean 4 ML(A) Subring Theorem, Kernel-Scaling LND Power Formula & Ideal Descent

- **Original Paper:** Roman Isaev, [arXiv:2612.02361](https://arxiv.org/abs/2612.02361)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0615c0e8f3e52f5d`), Lean 4.36.0 `2/2` (**2/2 ZERO AXIOMS `[]`**)
- **Files:** [`src/verify_lnd_makar_limanov.py`](src/verify_lnd_makar_limanov.py), [`lean/MakarLimanovLND.lean`](lean/MakarLimanovLND.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Roman Isaev ([arXiv:2612.02361](https://arxiv.org/abs/2612.02361), *On flexibility and Makar-Limanov invariant of fiber product*) constructs locally nilpotent derivations (LNDs) on affine fiber products `X x_Z Y = V(g_i(y) - f_i(x))` via kernel-scaled LND extensions and analyzes the Makar-Limanov invariant `ML(X) = cap_{D in LND(X)} ker(D)`.

## Our Verified Contribution

1. **100% Zero-Axiom (`2/2 []`) LND, Makar-Limanov Subring & Fiber-Product Descent Formalization (Lean 4):** Over ANY commutative unital ring `A`, proves with **ZERO axioms (`[]`)**: (a) for every derivation `D`, `ker(D)` is a unital subring, and `ML(A) = cap_{D in LND(A)} ker(D)` is a unital subring; (b) for every `D in LND(A)` and every `f in ker(D)`, the kernel-scaled derivation `f . D` satisfies the exact power identity **`(f . D)^n(x) = f^n * D^n(x)`** for all `n`, is again locally nilpotent, and obeys `ker(D) <= ker(f . D)`; AND (c) exact fiber-product ideal descent `D(h) = 0 -> D(a h) = D(a) h`!
2. **Exact Multivariate Polynomial LND & Fiber-Product Descent Audit (Python `0/0/0`):** Audits `75` Leibniz identities, `60` `(f D)^n = f^n D^n` & local-nilpotency checks on `Z[x, y, z]`, plus explicit descent to the fiber-product coordinate ring `Z[x, y, z]/(y^2 - z^3)`.
