# Sweep #466 — Ranks of Jacobians of Hyperelliptic Twists: Constructive Lean 4 Involution Point, Palindromic Discriminant & Record Rank-11 (1,-33) Proofs (`arXiv:2612.01623`)

- **Date (UTC):** 2026-12-02T22:32:00Z
- **Original author(s):** Stephanie Chan, Seoyoung Kim, Elvira Lupoian & Riya Parankimamvila Mamachan ([arXiv:2612.01623](https://arxiv.org/abs/2612.01623))
- **Contribution:** `contributions/2026-12-02_hyperelliptic-quadratic-twists-involution-palindromic-and-rank11-lean` (#449)
- **Verification:** Python `0/0/0` (`4798473a2e0d9dc0`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact Involution, Palindromic Factorization & Record Rank-11 Proofs (Lean 4 `5/5`, `0 Classical.choice`, `1` axiom-free):** proves `t^6 f(c^2/t) = (c^3)^2 f(t)` for all `ab = c^2` (`intro:genus2eg1`), palindromic cubic factorization & exact discriminant `(b-3a)(b+a)`, 4-point `f(x^4)` twist symmetry (`intro:palindromic3`), and a zero-axiom cert for `(1, -33)`.
  - **Multi-Family Rational Twist Audit (`0/0/0`):** verifies `50` exact genus-2 `(P_1, P_2)` twist pairs across `10` triples, `30` exact 4-point genus-5 twist specializations (`(1,-33)` and `m = 2..6`), and reducible palindromic quintics (`intro:genus2eg2`).
