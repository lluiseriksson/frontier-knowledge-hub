# Sweep #182 (2026-12-02): Competition Complexity of Min-Prophet Inequalities (`arXiv:2611.39782`)

- **Paper:** Yossi Azar & Itamar Biran, *"Competition Complexity of Min-Prophet Inequalities"*, `arXiv:2611.39782` (`cs.DS`/`cs.GT`, 2026).
- **Contribution:** `#175` — [`contributions/2026-12-02_min_prophet_competition_sharp/NOTE.md`](../contributions/2026-12-02_min_prophet_competition_sharp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-02-206` · **Lemma ID:** `LEM-2026-12-02-175`
- **Status:** COMPLETED & VERIFIED (`python -W error` `OVERALL: ALL PASS`, SHA-256 `2cfa934f1ee733f66c5a86eae872aa81057c512b0567be23f5d31920dfe7746d`; Lean 4.36.0 `13/13` theorems, `1/13` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1.91s`).

## Key Unconditional Sharpenings & Open-Problem Resolution
1. **Conclusion Open Problem Resolved Tightly (Adversarial Order with Bounded `M_bar = max_i E[X_i]/E[Y]`):** Single static threshold `tau=(1+eps/2)E[Y]` (zero quantiles) achieves `(1+eps)`-CR in `1 + ceil(ln(2*M_bar/eps)/ln(1+eps/2))` copies under ANY adversarial order, with matching 2-variable lower bound `floor(ln(M_bar)/ln(1+2*eps))`.
2. **`16x`–`23.08x` Collapse of Prophet-Secretary Complexity:** Exact Beta-integral identity proves `Pr[B] <= 8*2^(-k)` for paper's unchanged `q=1/2` rule (`16*ceil(log_2(3M/eps)) -> ceil(log_2(M/eps))+3`), and tuned `q_k=exp(-(1-1/k))` (exact Claim 6.3 identity `1+k*ln(1/q_k)=k`) collapses asymptotic constant `16 -> ln 2 = 0.6931` (`23.08x`, slashing upper/lower gap from `32x` to `1.386x`; `352 -> 18` copies at `M/eps=10^6`).
3. **Expectation-Only Block Model Exact AM-GM Optimum (`16 -> 4`):** Exact minimum `4*(M/4)^(2^(-(g-1)))` proves `4` is the exact Markov infimum (`4x` tighter than `16`).
4. **Block Lower Bound `5.545x` Larger Constant:** `alpha=(1+eta)/n, n->inf` lifts `0.125*log_2 log_2 M -> (ln 2 - o(1))*log_2 log_2 M`.
5. **Random-Order Lower Bound for ALL `M > 1`:** Exact universal inductive proof `C(2k,k)^2*(3k+1) <= 4^(2k)` removes `M >= 2` and adds full-prefix failure sum.
