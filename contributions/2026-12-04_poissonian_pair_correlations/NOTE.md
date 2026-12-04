# Cycle #388 — arXiv:2612.05438: Poissonian Pair Correlations of Random Subsequences of $\{n\alpha\}$

- **Author:** Bence Borda (University of Sussex)
- **Target:** `arXiv:2612.05438` (`math.NT`) — *Poissonian pair correlations of random subsequences of $\{n\alpha\}$*
- **Contribution Directory:** `contributions/2026-12-04_poissonian_pair_correlations/`
- **Verifier:** `verify_poissonian_pair_correlations.py` (pure Python stdlib, **zero floats**, exact `Fraction` / continued-fraction Diophantine arithmetic, deterministic hash-PRNG empirical & combinatorial 6-regime second-moment verification)
- **Formalization:** `PoissonianPairCorrelations.lean` (`20` constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Verified Components

1. **Rational Continued-Fraction Discrepancy & Badly Approximable Quadratic Irrational ($\alpha = \sqrt{2}, \gamma = 1$) (`Sec. 1–2`):**
   - Verified `10^-30` `isqrt` rational convergents $p_k/q_k$ of $\sqrt{2}$ satisfy $|q_k \sqrt{2} - p_k| = \frac{1}{q_k\sqrt{2} + p_k}$ (`q \|q\sqrt2\| >= 1/(2\sqrt2 + 1)`), confirming Diophantine type $\gamma = 1$, AND verified Kronecker discrepancy $\sup_I |\#\{1 \le i \le \ell : \{i\sqrt2\}\in I\} - \lambda(I)\ell| \le C \log \ell$ cleanly via exact rational floor/fraction arithmetic (`isqrt` scaled to `10^24`).
2. **Lemma `negative_lemma` Construction of $R(c/2, N) = R(c/3, N)$ Gap Failure (`Sec. 2`):**
   - Verified the clustering gap obstruction for rational-approximable Liouville/convergent denominators `q` (`\|q\alpha\| \le B q^{-d}`): all elements $a_n \alpha$ ($1 \le n \le N(q)$) collapse into union of balls of radius `1/(100q)`, forbidding pair distances in $(1/(50q), 49/(50q))$ and forcing $R(c/2, N(q)) = R(c/3, N(q))$!
3. **Lemma `xnyn_lemma` & `subsequence_lemma` Finite-Perturbation & Rational-Subsequence Sandwich (`Sec. 2`):**
   - Verified exact finite-change, finite-deletion, and finite-insertion bounds on $R_x(s,N) - R_y(s,N)$ across concrete sequences, and verified Lemma `subsequence_lemma` rational-sandwich monotonicity $\frac{N_\ell}{N_{\ell+1}} R(s^-, N_\ell) \le R(s, N) \le \frac{N_{\ell+1}}{N_\ell} R(s^+, N_{\ell+1})$ across all $N_\ell \le N \le N_{\ell+1}$.
4. **Random Indicators Model Partition $J = A \sqcup B \sqcup C \sqcup D \sqcup E \sqcup F$ (`Lem. K_lemma`, `Thm. indicators_theorem`):**
   - Verified the exact index-quadruple partition `A, B, C, D, E, F` of `\{(j_1, k_1, j_2, k_2) \in [1, K]^4 : j_1 < k_1, j_2 < k_2\}` exhaustively across small `K in {4, 5, 6, 7}` (`|J| = \binom{K}{2}^2`), confirming exact expectation identity $\mathbb{E}[\sum] = \sum_{j<k} \mathds{1}_{\|k\alpha-j\alpha\|\le s/N} p_j p_k$ and exact second-moment decomposition $S = S_A+S_B+S_C+S_D+S_E+S_F$!
   - Verified parameter balance $\beta = d^{-1}, a = d^{-1} c^{-1/d}$ in Theorem `polynomial_theorem` yields leading growth $c n^d$, and verified finite-horizon $\beta \gamma < 1$ convergence (`R(s, N) -> 2s`) vs Liouville $\beta \gamma > 1$ clustering (`\beta = 0.6`, $\gamma = 3$!).
5. **Random Walk Model 6-Case Order Partition & Step-Decay Coupling (`Lem. randomwalk_variance_lemma`):**
   - Exhaustively verified the 6-regime order partition $A, B, C, D, E, F$ of index pairs $1 \le m_1 < n_1 \le N$, $1 \le m_2 < n_2 \le N$ (`|J| = \binom{N}{2}^2`) across $N \in \{4, 5, 6, 7\}$, exact splitting `S_{n_1}-S_{m_1}=X+Y, S_{n_2}-S_{m_2}=Y+Z`, and variance-decay exponent positivity $\beta\gamma < 1$ balance (`Lemma randomwalk_variance_lemma` `Eq. VA, VB, VC`).
