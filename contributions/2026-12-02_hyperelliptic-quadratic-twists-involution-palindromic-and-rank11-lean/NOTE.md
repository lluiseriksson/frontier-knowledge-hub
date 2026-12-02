# Ranks of Jacobians of Hyperelliptic Twists: Constructive Lean 4 Involution Point, Palindromic Discriminant & Record Rank-11 (1,-33) Proofs

- **Original Paper:** Stephanie Chan, Seoyoung Kim, Elvira Lupoian & Riya Parankimamvila Mamachan, [arXiv:2612.01623](https://arxiv.org/abs/2612.01623)
- **Date (UTC):** 2026-12-02T22:32:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4798473a2e0d9dc0`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_hyperelliptic_twists.py`](src/verify_hyperelliptic_twists.py), [`lean/HyperellipticTwists.lean`](lean/HyperellipticTwists.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Stephanie Chan, Seoyoung Kim, Elvira Lupoian, and Riya Parankimamvila Mamachan ([arXiv:2612.01623](https://arxiv.org/abs/2612.01623), *On ranks of Jacobians of twists of hyperelliptic curves*) prove Theorem `intro:genus2eg1` (genus-2 curve `y^2 = x(x-1)(x-a)(x-b)(x-ab)` with `ab = c^2`), Theorem `intro:genus2eg2` (reducible palindromic quintics), Theorem `intro:palindromic3` (genus-5 curves `y^2 = f(x^4)` for palindromic cubics `f(x) = a*x^3 + b*x^2 + b*x + a`, including the record rank-11 example `(a, b) = (1, -33)`), and Example `exam:palin`.

## Our Verified Contribution

1. **Exact Cleared-Denominator Involution Point Identity (Lean 4):** Proves over `Int` for ALL `a, b, c, t` with `a*b = c^2` that `t^6 * f(c^2/t) = (c^3)^2 * f(t)`, certifying algebraically that BOTH `P_1 = (t, 1)` and `P_2 = (c^2/t, c^3/t^3)` lie identically on the quadratic twist `f(t)*y^2 = f(x)` (`intro:genus2eg1`).
2. **Exact Palindromic Cubic Factorization, Discriminant & 4-Point Twist Identities (Lean 4):** Proves `a*x^3 + b*x^2 + b*x + a = (x+1)*(a*x^2 + (b-a)*x + a)`, exact quadratic discriminant `(b-a)^2 - 4*a^2 = (b-3a)*(b+a)`, and 4-point twist symmetry yielding `(t, 1), (-t, 1), (1/t, 1/t^6), (-1/t, 1/t^6)` on `f(t^4)*y^2 = f(x^4)`, plus a zero-axiom certificate on `(a, b) = (1, -33)` (`(3a-b)*a = 36 = 6^2`, `(3a-b)/(4a) = 9`).
3. **Multi-Family Exact `Q(t)`-Twist Audit (Python `0/0/0`):** Verifies `50` exact `(P_1, P_2)` pairs across `10` genus-2 `(a,b,c)` families, `30` exact 4-point genus-5 checks (`(1,-33)` plus condition (ii) family `m = 2..6`), and reducible palindromic quintic factorization (`intro:genus2eg2`).
