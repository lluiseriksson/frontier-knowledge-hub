# Sweep #258 — Cut-Paste String Metrics & Line-95 Gap Quasi-Metric Repair (`arXiv:2611.40130`)

- **Date (UTC):** 2026-12-02T07:12:25Z
- **Original author:** Paul Burchard ([arXiv:2611.40130](https://arxiv.org/abs/2611.40130))
- **Contribution:** `contributions/2026-12-02_cut-paste-metrics-lemma1-sharpness-line95-trivial-collapse-and-gap-quasimetric-repair` (#237)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 9daab68cd5cf10b6`; Lean 4.36.0 `4/4`, `0 Classical.choice`):**
  - Exhaustive `4,096`-pair composition check, universal Lemma 1 sub-multiplicativity, and strict $|X|>w$ sharpness (`|X|=|Y|=w` collapses to `d=0`).
  - Author-notifiable proof that Burchard's unfinished line 95 axiom $\delta_\ell(Z,X)\le\delta_\ell(Z,Y)+\delta(X,Y)$ forces trivial collapse $d_\ell \equiv \delta$.
  - Constructive non-collapsing quasi-metric repair via rescaled insert weight $w_\ell = \ell w$ (verified on `abcdZZZZefghi` vs `abcdefghi`: `c_XY=2, c_YX_l1=6, c_YX_l4=3`).
