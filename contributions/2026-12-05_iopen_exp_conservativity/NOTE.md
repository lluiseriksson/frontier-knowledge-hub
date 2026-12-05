# Cycle #523: `IOpen + (Exp)` Conservativity via Hahn Formal Power Series (`arXiv:2611.32205`)

- **Paper:** Konstantin Kovalyov (Steklov Mathematical Institute of RAS), *Some conservativity results for weak arithmetic theories in a language with exponentiation* ([arXiv:2611.32205](https://arxiv.org/abs/2611.32205), `math.LO`)
- **Source Audited:** `papers/2611_32205/main.tex` (`517` lines, full read)

## Key Mathematical Contributions
1. **Main Conservativity Theorem (`Theorem 4.1`):** Every model `M` of `IOpen` admits an end-extension to a model of `IOpen + (Exp)` (`exp(1)=2`, `exp(x+y)=exp(x)exp(y)`, `exp(x)>x`), proving `IOpen + (Exp)` is `Pi_1`-conservative over `IOpen` and `\forall`-conservative over `Z-DOSR` (extending Wilkie's theorem, `Corollary 4.3`, and partially answering Jeřábek's question).
2. **Tower Construction via Hahn Series (`Prop 4.2` / `N_{i+1}`):** Using Shepherdson's theorem (`M^+ |= IOpen <-> M <=^{IP} RCF`), `M` is iteratively extended to integer parts of formal power series `R_i((X_i^{N^{-1} P_i}))` where each Hahn rank step maps the "big" additive subgroup `m_1 in P_{i+1}` to `X_{i+1}^{m_1}` while preserving `exp_i` on the "small" part `N_i`.
3. **Unprovability of `(Log)` (`Corollary 4.4`):** Since `IOpen + (Exp)` is `Pi_1`-conservative over `IOpen` while `TEIP_{2^x}^+ = IOpen + (Exp) + (Log)` is not, `(Log)` (`(x > 0) -> exists y, exp(y) <= x < exp(y+1)`) is independent of `IOpen + (Exp)`.

## Full TeX Source Audit (`main.tex`, `517` lines)
- **Line 155 (missing verb):** `"where \theta a \Delta_0-formula"` -> missing `"is"`.
- **Lines 360–368 (skipped axiom label):** Enumeration defines `(EF0)`–`(EF2)` (`start=0`), then switches to `start=4` for `(EF4)`, omitting label `(EF3)`.
- **Line 502 (macro inconsistency):** Writes `\mathcal L_{OSR}` instead of `\mathcal L_{\OSR}` (unlike lines 150, 225, 233, 416, 503).
- **Lines 273–287 (dead code):** Contains a commented-out `\iffalse ... \fi` block (`corollary_conservativity_of_RCF_over_OR`, `theorem_RCF_admits_QE_and_complete`).

## Verification Artifacts
- `verify_iopen_exp_conservativity.py`: Pure-stdlib zero-float verifier (`python -W error`) implementing exact Hahn formal power series (`supp >= 0, f(0) in Z`), testing ordered-ring axioms (`OR0`–`OR14`), discreteness, `Z-DOSR` modular division, divisible hull `N^{-1} P` equivalence & order, two-step Kovalyov exponential tower `(N_0, exp_0) -> (N_1, exp_1) -> (N_2, exp_2)`, explicit failure of `(Log)` at `X_0^1`, and `Remark line 373` derivation of `(EF0)` from `(EF1)+(EF2)`.
- `IopenExpConservativity.lean`: `20` constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
