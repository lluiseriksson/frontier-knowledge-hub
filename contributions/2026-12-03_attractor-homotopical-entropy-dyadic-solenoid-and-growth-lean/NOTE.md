# Homotopical Lower Bounds on Attractor Entropy: Constructive Lean 4 Dyadic Solenoid Z[1/2] Automorphism Group Algebra & Exponential Growth Scaling

- **Original Paper:** Natalia Averna, Hector Barge & J. J. Sanchez-Gabites, [arXiv:2612.02210](https://arxiv.org/abs/2612.02210)
- **Date (UTC):** 2026-12-03T02:44:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e4ed31a0d8b4e52f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_attractor_entropy.py`](src/verify_attractor_entropy.py), [`lean/AttractorEntropy.lean`](lean/AttractorEntropy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Natalia Averna, Héctor Barge, and J. J. Sánchez-Gabites ([arXiv:2612.02210](https://arxiv.org/abs/2612.02210), *Homotopical lower bounds on the entropy of attractors*) prove homotopical entropy lower bounds `h_top >= (log m)/r` for manifold homeomorphism attractors, including positive entropy forced by the topology of the dyadic solenoid.

## Our Verified Contribution

1. **Dyadic Solenoid `ℤ[1/2]` Automorphism Equivalence & Homotopical Exponential Growth (Lean 4 `2/2`, `0 Classical.choice`):** Proves constructively: (a) exact equivalence-relation laws on `ℤ[1/2] ≅ H^1(Σ_2; ℤ)` (`k / 2^n`) and exact mutual-inverse automorphism laws `mul2 (div2 x) ~ x` and `div2 (mul2 x) ~ x`; and (b) for EVERY homotopy growth base `m >= 2` and `n, r : Nat`: `n + 1 <= m^n < m^(n+1)` and exact `r`-period iteration scaling `(m^n)^r = (m^r)^n`.
2. **243-Check `ℤ[1/2]` Solenoid & Exponential-Growth Audit (Python `0/0/0`):** Audits 126 dyadic-rational `×2/÷2` automorphism checks and 117 exponential-growth and iteration-scaling checks.
