# Sweep #422 — The Topology of Real Tropical Linear Spaces: Constructive Lean 4 Signed Tropical Hyperfield ST, Left-Sum Algebra (V2), Reversibility & Commutative Forgetful Homomorphisms (`arXiv:2612.01369`)

- **Date (UTC):** 2026-12-02T20:29:28Z
- **Original author(s):** Jorge Alberto Olarte, Felipe Rincon & Ben Smith ([arXiv:2612.01369](https://arxiv.org/abs/2612.01369))
- **Contribution:** `contributions/2026-12-02_real-tropical-linear-spaces-signed-hyperfield-lsum-and-forgetful-homs-lean` (#405)
- **Verification:** Python `0/0/0` (`c3e7328b4a12f65e`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`):** proves over ALL `x, y, z in ST` that the covector left sum `x lsum y` lies in `x boxplus y`, is idempotent, has two-sided identity `-infty`, and is associative; proves hyperaddition commutativity & reversibility (`z in x+y <=> x in z-y`); proves commutative forgetful hyperfield homomorphisms `ST -> T, S -> K` (`cd:homomorphisms`); and certifies `ex:covector`.
  - **Exhaustive `1,331`-Triple Hyperfield & Laurent-Series Audit:** verifies full hyperaddition associativity & reversibility on `1,331` triples, `121` forgetful-hom pairs, and exact `Q[t, t^{-1}]` Puiseux valuation checks for `(V2)` & `(V3)` in `ex:covector`.
