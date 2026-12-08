# 2612.11357 — A Computational Scott Model for Complete Metric Spaces

- **Paper:** Pietro Di Gianantonio, Abbas Edalat, and Amin Farjudian, *A Computational Scott Model for Complete Metric Spaces*, `arXiv:2612.11357`
- **Core Results Formalized & Verified:**
  1. **Formal Ball Domain & Bounded-Complete Characterization (`thm:FIP_iff_homeo`, `prop:RId_Base_Independent`)**: Over $(X, d)$, formal balls $(x, r) \sqsubseteq (y, s) \iff d(x, y) \le r - s$ and $(x, r) \ll (y, s) \iff d(x, y) < r - s$ embed canonically via $i_{HB} : X \to \mathrm{RId}(F_C B_0, \ll_{H_C}) \cong RCL(B(X))$ into the free bc-domain; $X \cong \mathrm{Max}(\mathrm{RId}(F_C B_0, \ll_{H_C}))$ iff $(X, d)$ satisfies the finite intersection property (FIP) of closed balls.
  2. **Explicit Counterexample on $(\ell^\infty, \|\cdot\|_*)$ vs Dual $(\ell^\infty, \|\cdot\|_\infty)$**: Exact verification of $\|x\|_* = \|x\|_\infty + 2\limsup_{k\to\infty}|x_k|$ and the sequence $\overline{B}_*(2 e_n, 1)$ where every finite intersection contains $x^F = \sum_{n\in F} e_n$ ($\|x^F - 2 e_n\|_* = 1$) while $\bigcap_{n\in\mathbb{N}} \overline{B}_*(2 e_n, 1) = \emptyset$ ($1 \le \limsup |x_k| \le 1/2$).
  3. **Rational Formal-Ball & Consistency Verification**: Exact `Fraction` checks of poset transitivity, strict way-below interpolation, Helly's theorem on $\mathbb{Q}$, and non-semi-decidable triple-ball intersection predicates.
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_scott_bc_metric_spaces.py` -> exact rational formal-ball domain, consistency (`F_C B_0`), Helly 1D FIP, and $\ell^\infty$ $\|\cdot\|_*$ FIP counterexample checks (`OVERALL: ALL PASS`).
  - `lean lean/ScottBcMetricSpaces.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.
