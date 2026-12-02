# Sweep #354 — Refutation of Tesson & Thérien (2001) Conjecture 4 (BA_2 Program Length Problem): Independent Zero-Float & Zero-Classical.choice Lean 4.36.0 Proof (`github:kolinhuang0427/open-math-results (tesson-2001-plp-ba2)`)

- **Date (UTC):** 2026-12-02T16:42:13Z
- **Original author(s):** Kolin Huang (refuting Tesson & Thérien 2001 Conj. 4) ([source](https://github.com/kolinhuang0427/open-math-results/tree/main/targets/tesson-2001-plp-ba2))
- **Contribution:** `contributions/2026-12-02_tesson-therien-2001-conj4-ba2-plp-refutation-independent-lean4-audit` (#336)
- **Verification:** Python `0/0/0` (`7956192305d350ed`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Independent Verification & Machine-Checked Lean 4.36.0 Formalization of Kolin Huang's Refutation of Tesson & Thérien (2001) Conj. 4:** certifies the 6-element aperiodic syntactic monoid `BA_2` (associativity, identity, aperiodicity `x^2 = x^3` across all `6^3 = 216` triples) in pure kernel arithmetic (`ba2_monoid_axioms_and_aperiodicity_cert`).
  - **Universal Constructive Proof of the Exponential `2^{Omega(n)}` Weight Lower Bound (Lemmas 3 & 4):** proves in zero-`Classical.choice` Lean 4 that every signed-sum separating linear form on the `BA_2` witness slab satisfies `|c_j| >= 2^j`, forcing `L1(c) >= 2^{m+2}` and minimum program length `L >= 2^m = 2^{n/3}` (breaking `O(n)` and matching `Omega(2^{n/3})`).
  - **Exact Pure-Stdlib Re-Audit (`AST 0/0/0`) of Kolin Huang's Counterexample Family:** independently verifies all 5 test suites (`m = 2..8`, witness slab evaluations `L*_m(p) in {0, 1}` and cardinality gap `2^{m+4} < 2^{2m+1}` for `m >= 4`).
