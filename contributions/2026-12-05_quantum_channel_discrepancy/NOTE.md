# Cycle #431 — Projection Discrepancy and Collective Tests for Unital Quantum Channels (`arXiv:2403.11454`)

**Authors:** Ning Ning (`math.QA`)  
**Deliverables:**
- `verify_quantum_channel_discrepancy.py` — Pure-stdlib zero-float rational & sqrt-interval verifier (`python -W error`, `OVERALL: ALL PASS`)
- `QuantumChannelDiscrepancy.lean` — 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`, `0 Quot.sound`)
- `cert_quantum_channel_discrepancy.json` — Deterministic SHA-256 certificate (`ea5514ea64bf69b5c5b3ea821ee443ecb36eeea68707ba626c0bbabf32df4792`)

## Audited Results
1. **Sharp Centered Comparison & Dimension Constant $K_n$ (`Theorem thm:centered-dimension`, `Eq. eq:dimension-constants`):**
   - Verified $(\sqrt{k} - \sqrt{k-1})^2 \in [1/(4k), 1/(4(k-1))]$ via exact algebraic squaring (`k = 2..32`) and bracketed $K_n = 2 \sum_{j=1}^{\lfloor n/2\rfloor} d_j^2$ across $n \in \{2, 4, 6, 8, 16, 32, 64\}$ against its harmonic envelope.
   - Exhaustively verified $| \sum_{j \in S} w_j |^2 \le \min(|S|, \lfloor n/2\rfloor) \le |S|$ across all `2^n - 1` nonempty subsets for $n = 4, 6$ and checked $A_{ij} = (1 + w_i w_j)/n \ge 0$, confirming $\lambda(\Psi_n) = K_n/n$ and $\delta(\Psi_n) = 1/n$ (`1/64 = 0.015625` at `n = 64`).
2. **Binary Symmetric Channel 2-Copy Amplification (`Section 4`):**
   - Exhaustively swept all `225` nonzero `(S, T)` subset pairs of $\mathcal{B}_\rho^{\otimes 2}$ on $M_4$ for $\rho \in \{1/5, 3/5, 4/5\}$.
   - Confirmed exact one-use/two-use formulas $\delta_1 = \rho/2$, $\delta_2 = (2\rho + \rho^2)/4 > \delta_1$ (attained at ranks `(1, 1)`), and cut-norm invariance $\epsilon_1 = \epsilon_2 = \rho/4$. At $\rho = 0.6$, $\delta_1 = 0.30 \to \delta_2 = 0.39$ (`+30%` relative jump) while $\epsilon_k = 0.15$.
3. **Finite-Copy Balanced Block Channel Endpoint (`Corollary cor:finite-copy-endpoint`):**
   - Verified tensor-block minimum trace invariance $\delta(\mathcal{F}_{\lfloor n/2\rfloor}^{\otimes k}) = 1 - (\lfloor n/2\rfloor / n)^k$ for $n \in \{2, 3, 4, 5\}$ and $k \in \{1..4\}$ (`2/3, 8/9, 26/27, 80/81` at `n=3`, `1/2, 3/4, 7/8, 15/16` at `n=4`).
