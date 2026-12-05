# Cycle #531: Independence of `cov(N^s)` and `non(N^s)` for `s`-Hausdorff Null Ideals (`arXiv:2611.29506`)

- **Paper:** Tatsuya Goto, *The cardinal invariants of the $s$-dimensional Hausdorff null ideal are independent of $s$* ([arXiv:2611.29506](https://arxiv.org/abs/2611.29506), `math.LO`)
- **Source Audited:** `papers/2611_29506/hausdorff-measure-cardinals-en.tex` (`464` lines, full read)

## Key Mathematical Contributions
1. **`non(\scrN^s) = \non(\HDZ)` (`Theorem 2.1`, `Theorem 4.1`):** Proves `non(\scrN^s) = \non(\scrN^t)` for all `0 < s, t < 1`, both via Y. Wang's `\{0,1\}`-dimension law on Turing ideals `I(A)` (`Thm 2.1`) and independently via Ren–Wang's Furstenberg set theorem (`Thm 4.1`), resolving Shelah–Stepr\=ans (2005, Question 7.1).
2. **`cov(\scrN^s) = \cov(\scrN^t)` (`Lemma 3.1`, `Theorem 3.2`):** Using Ren–Wang's lower bound `\dim_\mathrm{H}(E) \ge \min\{s+t, (3s+t)/2, s+1\}` at `(s, 2s)` to obtain `\dim_\mathrm{H}(E) \ge 2\Phi(s)` where `\Phi(s) = \min\{\frac{5}{4}s, \frac{1+s}{2}\} > s`, together with H\"older Cantor-plane folding maps `g: 2^\omega \to [0,1]^2` and `h: 2^\omega \to [0,1]`, iterates finite steps `s_{i+1} < \Phi(s_i)` to prove `cov(\scrN^s) = \cov(\scrN^t)` for all `0 < s, t < 1`, resolving Elekes–Stepr\=ans (2019, Problem 5.4).

## Full TeX Source Audit (`hausdorff-measure-cardinals-en.tex`, `464` lines)
- **Lines 361 & 435 (`0 < s < t < \Phi(s)` monotonicity note):** Both proofs restrict cleanly to `s < t < \Phi(s)` for the hard direction (`\cov(\scrN^s) \le \cov(\scrN^t)` and `\non(\scrN^t) \le \non(\scrN^s)`), leaving implicit the trivial reverse direction from ideal inclusion `\scrN^s \subseteq \scrN^t` whenever `s < t`.
- **Line 445 (`|Y| = |X|` via `g^{-1}[E]`):** Explicitly requires `E \subseteq [0,1]^2` (`0 \le \frac{u}{2}x + \frac{v}{2} \le 1` for `x, u, v \in [0,1]`) and surjectivity of `g` onto `[0,1]^2` so `|Y| \ge |E| = |X|` alongside the 4-to-1 upper bound `|Y| \le 4|E|`.
- **Line 322 (`|I(A)| = |A|`):** Relies implicitly on `\non(\HDZ) \ge \aleph_1` (countable subsets of `2^\omega` lie in `\HDZ`) so `\aleph_0 \cdot |A| = |A|`.
- **Preamble clutter (`lines 9, 18, 20, 21, 102–116, 175–186`):** Duplicate `\usepackage{framed}`, both `color` and `xcolor`, and unused draft macros (`\needtocheck`, `\todo`, `reason`).

## Verification Artifacts
- `verify_hausdorff_null_ideal_invariants.py`: Pure-stdlib zero-float verifier (`python -W error`) using exact `fractions.Fraction` across `s = k/100` (`k=1..99`) checking `\Phi(s) > s`, Ren–Wang `\min\{3s, 5s/2, s+1\} = 2\Phi(s)`, `2/3` crossover, finite step chains `(s_0, ..., s_m)` across `t`, dyadic H\"older scaling & `2`-to-`1`/`4`-to-`1` endpoint fibers of `h, g`, `E \subseteq [0,1]^2`, and finite ideal `cov`/`non` monotonicity.
- `HausdorffNullInvariants.lean`: `20` constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
