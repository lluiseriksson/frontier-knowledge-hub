# Exact Verification of Order-Optimal Matrix Completion via Nuclear Norm Minimization (arXiv:2612.05894)

**Paper:** *Achieving Order-Optimal Matrix Completion via Nuclear Norm Minimization* (Hao Yan, Yuhang Cao, Yao Tong, Qiaosheng Zhang, Chaochao Lu, Xia Hu, Bowen Zhou, 2026).  
**Primary Breakthrough:** Closes the longstanding $\log(2\mu r)$ gap in entrywise nuclear-norm matrix completion under standard subspace incoherence $\mu$ alone, reducing sample complexity from $O(\mu nr \log n \log(2\mu r))$ (Ding & Chen) to the information-theoretically optimal $O(\mu nr \log n)$ across the entire range $\mu r \le n$ with no singular-value condition-number assumptions, alongside a field-independent $\mu_{\mathrm{alg}} nr \log(n/\delta)$ minimum-rank identifiability bound over arbitrary finite fields $\mathbb{F}_q$.

## Key Verified Claims & Exact Constructions
1. **Full-Sample Distinct-Label U-Statistic & Batch Representation (`Prop. batchrep`, `eq:ustat`–`eq:tel`):**  
   On the exact benchmark from §2.3 ($n=2$, $U=(3/5, 4/5)^\top$, $V=(5/13, 12/13)^\top$, $m=7$ draws $((1,1),(1,1),(2,2),(1,2),(1,1),(2,1),(2,2))$ with repeated positions and leftover labels when $b_k = \lfloor 7/k \rfloor$), exact rational arithmetic over all $7! = 5040$ permutations confirms entrywise equality of $\mathbb{E}_\pi[\overline B_1 \cdots \overline B_k S \mid \boldsymbol\omega] = W_k$ and $\mathbb{E}_\pi[\mathcal{P}_{T^\perp} D_1 \overline B_2 \cdots \overline B_k S \mid \boldsymbol\omega] = \mathcal{P}_{T^\perp} Y_k$ for $k=1,2,3$, exact telescoping $\mathcal{P}_T Y_k = W_{k-1}-W_k$, and falling-factorial weights $b^k/(m)_k$.
2. **Tangent-Space Projection, Rank-One Leverage Bound & $L_s(S)$ Normalization (`Lem. duality`, `Lem. cher`, `eq:norm`):**  
   Verified $\|v_{ij}\|_F^2 = P_{ii} + Q_{jj} - P_{ii}Q_{jj} \le 2a$, deterministic least-squares residual bound $1/3 + 1/(4n) < 1$ for $n \ge 2$, and exact unit $L_s(S)=1$ sharpness across row, column, and entrywise terms on disjoint block-diagonal rank-$r$ polar factors.
3. **Inverse-Degree Batch-Moment Pairing (`Sec. 2.4`, `Prop. approxcert`):**  
   With $b_k = \lfloor m/k \rfloor \ge m/(2k)$ and $s_k = 4K/k \ge 4$, degree $k$ cancels identically in both $s_k a / h_k \le 1/d$ and $k s_k = 4K$.
4. **Finite-Field Rank Loss, Zero-Pattern Matrix & Witness Cost (`Lem. ff-bases`, `Lem. ff-zero`, `Prop. ff-witness`):**  
   Verified support-scale invariance $P_D \preceq P_L \implies |\operatorname{supp} D| \ge \lambda \dim D$, Rónyai's upper-triangular evaluation matrix rank bound $\le \binom{k+sD}{k}$ over $\mathbb{F}_3, \mathbb{F}_5$, and greedy peeling rank-cost bounds $r - b \le t/L + d/L^2 \implies d \ge \frac{1}{2} L^2(r-b)$, $d \ge L/2$.

## Verification Files
- [verify_order_optimal_matrix_completion.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_order_optimal_matrix_completion/verify_order_optimal_matrix_completion.py): Zero-float pure-stdlib rational & finite-field verifier producing [cert_order_optimal_matrix_completion.json](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_order_optimal_matrix_completion/cert_order_optimal_matrix_completion.json).
- [OrderOptimalMatrixCompletion.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_order_optimal_matrix_completion/OrderOptimalMatrixCompletion.lean): 20 zero-dependency, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true` Lean 4.36.0 theorems.
