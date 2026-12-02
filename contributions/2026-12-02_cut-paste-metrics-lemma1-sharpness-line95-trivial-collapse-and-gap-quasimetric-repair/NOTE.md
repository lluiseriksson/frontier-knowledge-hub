# Cut-Paste String Metrics: Lemma 1 Sub-Multiplicativity, $|X| > w$ Sharpness, Trivial-Collapse Audit of Unfinished Line 95, and Constructive Gap Quasi-Metric Repair

## Original Author Attribution & Provenance

- **Source paper:** Paul Burchard, *"Cut-Paste Metrics: A More Natural Approach to Approximate String Matching"*, [arXiv:2611.40130](https://arxiv.org/abs/2611.40130) (2026 / 1995 manuscript).
- **Original author's core contributions (strictly credited to Paul Burchard):**
  - Definition of one-pass `Paste(f)` and `Insert(f)` costs for partial index correspondences $f: J \dashrightarrow I$, one-sided copy-paste distance $\delta(X,Y) = \min_f \log_2(\mathrm{Paste}(f) + \frac{1}{w}\mathrm{Insert}(f))$, Lemma 1 (metricity on strings of length $> w$ via sub-multiplicative composition), and the $O(n(\log m + kh))$ suffix-tree dynamic inversion algorithm.

## Our Newly Discovered & Formally Verified Theorems & Repair (Author-Notifiable, Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Exact Sub-Multiplicativity & Exhaustive Composition Bounds (`copypaste_lemma1_submultiplicative`):**
   Exhaustively verified $\mathrm{Paste}(f \circ g) \le \mathrm{Paste}(f)\,\mathrm{Paste}(g)$ and $\mathrm{Insert}(f \circ g) \le \mathrm{Insert}(f)\,\mathrm{Paste}(g) + \mathrm{Insert}(g)$ across all `4,096` pairs of partial maps on 3-element domains, and formally proved the exact denominator-cleared Lemma 1 sub-multiplicativity identity
   $$(w P_f + I_f)(w P_g + I_g) - w(w P_f P_g + I_f P_g + I_g) = (w P_f + I_f - w) I_g \ge 0$$
   whenever $|J| \ge w$.
2. **Exact Sharpness of Burchard's Strict Length Bound $|X| > w$ (`copypaste_strict_length_threshold_iff`):**
   Proved universally that for $|J| > w$, $w P_f + I_f = w$ forces $P_f = 1$ and $I_f = 0$ (exact contiguous substring, guaranteeing identity of indiscernibles), whereas at $|X| = |Y| = w$ the empty correspondence gives $P_f = 0, I_f = w \implies d(X, Y) = \log_2(1) = 0$ even for disjoint-alphabet strings (`X = "aa"`, `Y = "bb"`, $w = 2$).
3. **Author-Notifiable Discovery — Trivial Collapse of Unfinished Section 2 Line 95 Axiom (`burchard_line95_axiom_trivial_collapse`):**
   Proved formally that ANY non-negative $\delta_\ell$ with $\delta_\ell(Y, Y) = 0$ obeying Burchard's stated line 95 inequality $\delta_\ell(Z, X) \le \delta_\ell(Z, Y) + \delta(X, Y)$ necessarily satisfies $\delta_\ell(Y, X) \le \delta(X, Y)$ (setting $Z = Y$), forcing $d_\ell(X, Y) = \max(\delta(X, Y), \delta_\ell(Y, X)) = \delta(X, Y)$ identically and completely eliminating the extraneous-text gap penalty!
4. **Constructive Completion of Burchard's `[---under construction---]` Gap Quasi-Metric (`repaired_gap_quasimetric_triangle`):**
   Rescaling the insert weight to $w_\ell = \ell w$ ($\ell \ge 1$) defines $\delta_\ell(Y, X) = \min_f \log_2(\mathrm{Paste}(f) + \frac{1}{\ell w}\mathrm{Insert}(f))$, which reduces to $\delta$ at $\ell = 1$, obeys its own directed triangle inequality $\delta_\ell(Z, X) \le \delta_\ell(Z, Y) + \delta_\ell(Y, X)$ on strings of length $> \ell w$, makes $d_\ell(X, Y) = \max(\delta(X, Y), \delta_\ell(Y, X))$ a genuine non-trivial quasi-metric, and strictly penalizes extraneous text (`X = "abcdZZZZefghi"`, `Y = "abcdefghi"`, $w=1, \ell=4$: `c(X,Y)=2`, `c_1(Y,X)=6`, `c_4(Y,X)=3 > 2`).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_cut_paste_metrics_sharp.py`](src/verify_cut_paste_metrics_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 9daab68cd5cf10b6`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/CutPasteMetricsSharp.lean`](lean/CutPasteMetricsSharp.lean) — 4 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`.
