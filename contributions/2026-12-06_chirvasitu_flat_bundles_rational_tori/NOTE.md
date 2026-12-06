# Flat Algebra Bundles, Projective Flatness, and Classification of Rational Non-Commutative Tori

- **arXiv:** [2509.10812](https://arxiv.org/abs/2509.10812)
- **Author:** Alexandru Chirvasitu
- **Domain:** Operator Algebras, Algebraic Topology & Noncommutative Geometry
- **Theorem Target (`#1050`):** Theorems `th:protoriok` and `th:rat.n.tori` (*Algebra bundles, projective flatness and rationally-deformed tori*)

## Core Results Captured

1. **Classification of Flat Matrix Bundles & Projectively Flat Bundles over Pro-Tori (Theorem `th:protoriok`):**
   Over any pro-torus `T`, isomorphism classes of projectively flat rank-`q` complex vector bundles biject via the first Chern class onto Cech cohomology `H^2(T, Z)`, while isomorphism classes of flat `q x q` matrix bundles biject via the Brauer/torsion obstruction class `\beta_q(A)` onto `H^2(T, \mu_q)` (`\mu_q =` `q`-th roots of unity).
2. **Isomorphism Criterion for Stabilized Rational Non-Commutative `n`-Tori (Theorem `th:rat.n.tori`):**
   For integers `m, m', n, n' >= 1` and rational skew-symmetric matrices `\theta \in M_n(Q)`, `\theta' \in M_{n'}(Q)`, one has a `C^*`-algebra isomorphism `C(T^n_\theta) \otimes M_m \cong C(T^{n'}_{\theta'}) \otimes M_{m'}` iff `n = n'`, `m = m'`, and `\theta' \in \{T \theta T^t : T \in GL(n, Z)\} + M_n(Z)`.
3. **Bundle-Theoretic Reinterpretation of Rieffel & Hoegh-Krohn-Skjelbred Invariants:**
   Recovers and refines Disney-Elliott-Kumjian-Raeburn's rational `n`-torus classification entirely through flat `PGL_q` bundle invariants and integral congruence orbits modulo `M_n(Z)`, bridging Rieffel cancellation and HKS cocycle invariants.

## Verification Artifacts

- `verify_chirvasitu_flat_bundles_rational_tori.py`: Zero-float stdlib Python check verifying (1) exact `GL(n, Z)` congruence orbits `T \theta T^t mod M_n(Z)` on skew-symmetric rational matrices `\theta \in M_n(Q)` (`n = 2, 3, 4`) via exact `Fraction` arithmetic, preserving skew-symmetry and common denominator invariants, and (2) `H^2(T^n, \mu_q) \cong (Z/qZ)^{\binom{n}{2}}` Azumaya/flat-bundle isomorphism counts matching skew-symmetric `n x n` classes mod `q`.
- `ChirvasituFlatBundlesRationalTori.lean`: Lean 4.36.0 formalization of 20 torus cohomology rank `binom(n,2)`, projective flatness bundle rank `q`, and congruence determinant identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
