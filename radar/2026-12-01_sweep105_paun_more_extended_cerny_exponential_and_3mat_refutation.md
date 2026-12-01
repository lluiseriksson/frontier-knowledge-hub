# Radar Sweep #105 — Complete Refutation of Udrea Păun's Conjecture 2.13 ("More Extended Černý Conjecture", `arXiv:2611.41266`)

- **Date:** 2026-12-01
- **Target:** Udrea Păun, *$G^+$ Method and Černý Conjecture* (`arXiv:2611.41266`, 30 Nov 2026)
- **Contribution:** [`contributions/2026-12-01_paun-more-extended-cerny-exponential-and-3mat-refutation/NOTE.md`](../contributions/2026-12-01_paun-more-extended-cerny-exponential-and-3mat-refutation/NOTE.md)
- **Key Breakthroughs:**
  1. **All-$n \ge 15$ Exponential Refutation of `Conjecture 2.13`:** Mixed-radix Euler/base-3 counter $\mathcal{C}_n \subseteq N_n^{(0,1)}$ ($|\mathcal{C}_n| \le \lceil 2n/3 \rceil + 2$) with exact shortest Markov product length $L_{\min}(\mathcal{C}_n) = M(n)+1 = \Theta(3^{n/3}) > (n-1)^2$ for EVERY integer $n \ge 15$ ($n=15: 244>196$, $n=16: 325>225$, $n=17: 487>256$, $n=18: 730>289$; proved all-$n$ in Lean 4 + exact subset-BFS certified).
  2. **Minimal 3-Matrix Landau/CRT Counterexample ($|\mathcal{C}|=3$, Only ONE Non-Row-Allowable Matrix):** $\{A_0, G, Z\} \subseteq N_n^{(0,1)}$ with $G$ permutation and $Z \in S_n^{(0,1)}$ row-stochastic achieves exact $L_{\min} = \prod p_i + 1 = \exp((1+o(1))\sqrt{n\log n}) \gg (n-1)^2$ ($n=19: 421>324$; $n=28: 2311>729$; $n=41: 30031>1600$).
  3. **All-Even $n \ge 16$ Binary-Counter Family ($2^{n/2}+1 > (n-1)^2$) & Exact Resolution of `Problems 1.23–1.24`:** $\#_a(P) = \sum_{\emptyset\ne V\subseteq[n]} (2^{r_a(V)}-1)$, giving $3^n - 2^n$ for all permutation matrices (proved in Lean 4).
- **Verification:** Python `SHA256-16: 59a83202e1a3fff6` (`0.59s`, `AST 0/0/0`), Lean 4.36.0 `PaunCernyRefutation.lean` (7/7 theorems, 1 axiom-free, `3.53s`, `0 Classical.choice`).
