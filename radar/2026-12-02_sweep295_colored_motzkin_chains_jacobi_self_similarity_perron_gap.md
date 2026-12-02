# Sweep #295 — Colored Motzkin Spin Chains ($t < 1$): Author-Notifiable Exact Self-Similarity & Zero-Compactness Proof of Lemma 7.2 (`ell_* = 0`) (`arXiv:2612.00117`)

- **Date (UTC):** 2026-12-02T10:20:49Z
- **Original authors:** Fan Wang & Marius Lemm ([arXiv:2612.00117](https://arxiv.org/abs/2612.00117))
- **Contribution:** `contributions/2026-12-02_colored-motzkin-chains-jacobi-self-similarity-explicit-zero-compactness-perron-gap` (#275)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 9842c7298cf99c89`; Lean 4.36.0 `5/5`, `0 Classical.choice`):**
  - **Author-notifiable exact self-similarity & explicit zero-compactness upgrade of Lemma 7.2:** deleting row/col 0 of $T_s^{(\ell)}$ yields EXACTLY $t^2 T_s^{(\ell-1)}$, replacing Wang & Lemm's 175-line non-constructive compactness proof with explicit constants holding for ALL $\ell \ge 0$ ($\ell_*=0$), ALL $s \ge 1$, and ALL $t \in (0,1)$: $u_\ell(0)^2 > (1-t^2)/(2-t^2)$, $\mu_2^{(\ell)}/\lambda_\ell \le t^2$, and sign-flip negative gap $|\mu_{\ell+1}^{(\ell)}|/\lambda_\ell \le 1 - 2(1-t^2)/((2-t^2)(1+2\sqrt{s}t)+3-2t^2) < 1$.
  - Proves exact closed-form HS norm & truncation tail telescoping identity in Lean 4, brute-force verifies all $5^5=3,125$ colored words against Lemma 7.1 recursion & eq. (7.17), and verifies all spectral bounds across 60 $(s,t,\ell)$ triples via pure-$\mathbb{Q}$ rational Sturm sequences.
