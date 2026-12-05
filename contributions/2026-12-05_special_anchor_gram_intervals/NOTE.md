# Cycle #462 — arXiv:2612.00547 (`On the Zeros of the Riemann Zeta Function on Special Anchor Gram Intervals`)

**Author:** Kirill V. Kapitonets (Bauman MSTU / MCC EuroChem, Moscow)
**Source:** [arXiv:2612.00547](https://arxiv.org/abs/2612.00547) (`lean_SpecialAnchorGramIntervals_1_4_Final_en.tex`, accompanied by Mathlib Lean files `SpecialAnchorGramIntervals_1_2.lean` & `UTrajectoryExpansion_1_1.lean`)

## Key Findings & Independent Verification

1. **Special Gram Intervals & Stretching Bijection (Section 1):**
   - Special Gram intervals $\mathcal{G}_r^{(\ell)} = (t_{r-1}, t_{r+\ell-1}]$ have $S(t_{r-1}+0) = S(t_{r+\ell-1}+0) = 0$, guaranteeing exact zero count $\Delta N = \ell$ and additive concatenation $\mathcal{G}_r^{(k)} \cup \mathcal{G}_{r+k}^{(m)} = \mathcal{G}_r^{(k+m)}$.
   - Audited $432$ `(r, k, m)` triples for additivity and verified constructive bijectivity of $M(n, j) = \sum_{i < n} m_i + j$ across variable multiplicity vectors (e.g., total counted ordinates `12` and `11`).
2. **Anchor Points & 4-State Automaton $A_4 (A_3^*) A_1 (A_2^*) A_4$ (Section 2):**
   - For normalized coordinates $X_k = \frac{\gamma_k - \bar{t}_k}{\bar{t}_{k+1} - \bar{t}_k} - \frac{1}{2}$ and $Y_k = \frac{\gamma_{k+1} - \bar{t}_{k+1}}{\bar{t}_{k+1} - \bar{t}_k} + \frac{1}{2}$, we proved the exact algebraic identity $Y_k - X_k = \frac{\gamma_{k+1} - \gamma_k}{\bar{t}_{k+1} - \bar{t}_k} \ge 0$, explaining why the half-plane $Y_k < X_k$ is empty.
   - Over $3,654$ realizable consecutive non-decreasing zero triples on anchor grids, all observed transitions match `{A1->(A2,A4), A2->(A2,A4), A3->(A1,A3), A4->(A1,A3)}`.
   - Proved the transition matrix satisfies **$M^2 = J_4$** (all-ones $4 \times 4$), so closed $A_4 \to \dots \to A_4$ walks of length $m \ge 2$ number $2^{m-2}$ and partition uniquely into compositions of prime special-anchor-Gram blocks ($m - 1$ choices for each block of length $m \ge 2$, matching $\sum_{c \models m} \prod (r_i - 1) = 2^{m-2}$).
3. **Off-Critical Zero Shift & Modified Cauchy-Riemann Criterion (Section 3):**
   - Verified zero-conservation invariants (`120` `(m, loops)` configurations: $\text{reg}_U + 2\,\text{loops}_U = m = \text{reg}_U + 2\,\text{offCritPairs}$, forcing $\text{loops}_U = \text{offCritPairs}$) and exact modified Cauchy-Riemann equivalence on $162$ exact rational test jets at $U = 0$: $(\nabla U = (0,0)) \iff (W_\sigma + \theta'(t_0) W = 0)$.
4. **Euler-Maclaurin / Binomial-Euler $S(k, N)$ Tail & Threshold $K = \lceil 2N\log N \rceil$ (Section 4):**
   - Verified exact rational Bernoulli numbers up to $B_{12} = -691/2730$, exact rational $S(k, N)$ bounds ($24$ `(N, k)` points), the elementary bound $2(N-1)^N < N^N$ (i.e. $(1 - 1/N)^N < 1/2$ via Bernoulli binomial inequality for $N \in [2, 30]$), and interval-certified truncation integers $K = \lceil 2N\log N \rceil$ (`N=3 -> 7`, `5 -> 17`, `10 -> 47`, `20 -> 120`, `50 -> 392`, `100 -> 922`).
   - Audited the $10$-step telescoping micro-step sign-preservation chain $U^{(q+1)} = U^{(q)} + \Delta_{q+1} Q_{q+1}$ under $|m_{q+1}| < M_q$.

## Paper Audit Note on Existing Mathlib Formalization
- Kapitonets's accompanying `.lean` files (`SpecialAnchorGramIntervals_1_2.lean`, `UTrajectoryExpansion_1_1.lean`) compile via Mathlib (`[propext, Classical.choice, Quot.sound]`). Our Cycle #462 contribution provides an **independent, zero-dependency, zero-`Classical.choice` / zero-`Quot.sound` Lean 4.36.0 module** (`SpecialAnchorGramIntervals.lean`, 20 constructive theorems) alongside a **pure-stdlib zero-float rational verifier** (`verify_special_anchor_gram_intervals.py`).
