# Sweep #301 — Minimal No-Input UC Causal Network: Author-Notifiable Appendix B Lemma 1 Proof-Bug Repair & `22.6x` Measurement-Noise Sharpening (`arXiv:2612.00261`)

- **Date (UTC):** 2026-12-02T10:31:51Z
- **Original authors:** Saurabh Sihag, Partha Patra & A. K. Pan ([arXiv:2612.00261](https://arxiv.org/abs/2612.00261))
- **Contribution:** `contributions/2026-12-02_uc-no-input-causal-network-lemma1-overlap-repair-and-exact-noise-cubic-sharpening` (#281)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 7c4a3fda8c28ab47`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - **Author-notifiable Appendix B Lemma 1 proof-bug repair:** exposes 14 double-counted hidden-variable indices (`s_{t1} ∩ s_{t2}` has 7 overlaps, `s_{t'1} ∩ s_{t'2}` has 7 overlaps, giving counterexample $s_{33}=1 \implies \sqrt{2}>1$ to eq. 1213) and repairs Lemma 1 cleanly via the disjoint `31 + 29 = 60` partition $(\mathcal{S}_0, \mathcal{S}_1)$ — certifying BOTH repaired Lemma 1 and Theorem 1 ($\mathcal{W} \ge 0$) in zero-`Classical.choice` Lean 4!
  - **Exact closed-form noise polynomial & `22.6x` Table 1 improvement:** derives $64\mathcal{W}(u,\theta) = 5 - 4u\sin 2\theta - 6u\cos 2\theta + u^2\cos^2 2\theta$ with exact optimality cubic $3\tan^3 2\theta - \tan^2 2\theta - 1 = 0$ giving $u_c^* = 0.742740\dots < 0.745$ (`22.6x` past the paper's claimed `10^{-4}` margin; certified axiom-free at $\tan\theta = 9/25, u = 74275/100000$), plus noiseless cubic $3t^3-2t^2+2t-2=0$ and pure-$\mathbb{Q}$ improvements to $v_c < 0.9254$ and $u_c = v_c < 0.9507$.
