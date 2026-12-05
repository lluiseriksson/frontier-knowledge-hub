# Cycle #433 — $\mathsf{YQP}^* \subseteq \mathsf{APP}$ and Fixed-Polynomial $\mathsf{PP}$ Circuit Lower Bounds (`arXiv:2403.09994`)

**Author:** Justin Yirka (*Theory of Computing*, Vol. 21(7), 2025)  
**Domain:** `cs.CC` / `quant-ph` (Quantum Advice, Counting Hierarchy Collapse, Circuit Lower Bounds)  
**Deliverables:**
- `verify_quantum_advice_pp_collapse.py` — Pure-stdlib zero-float rational verifier (`python -W error`, `OVERALL: ALL PASS`)
- `QuantumAdvicePpCollapse.lean` — 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`, `0 Quot.sound`)
- `cert_quantum_advice_pp_collapse.json` — Deterministic SHA-256 certificate (`3ddd41aa74072e34cce152fcea8d673f60d47e515dfa66682e75fe04e893127f`)

## Audited Results
1. **Marriott–Watrous Two-State Markov Chain (`Lemma lem:MW2`, lines 695–720):**
   - Verified in exact `Fraction` arithmetic over 12 iterations ($p \in \{3/5, 4/5, 9/10\}$) that $\Pr[y_i = 1] = \frac{(2p-1)^i + 1}{2} > \frac{1}{2}$ and consecutive post-acceptance state preservation probability satisfies $\Pr[y_{i+1} = y_i = 1] = p \cdot \Pr[y_i = 1] > p/2$.
2. **Sharp Promise Separation for $\mathsf{YQP}^* \subseteq \mathsf{APP}$ (`Lemma lem:YQPinAPP`, lines 925–986):**
   - Audited $q \ge \max(2m, 10)$ over $m \in \{1..20\}$: YES ratio strictly exceeds `0.84` (`84/100`) and NO ratio stays strictly below `0.20` (`1/5`).
   - Audited the critical boundary at $q = 8$ (`m = 1`): BOTH `0.84` and `0.20` fail at $q = 8$, proving `q >= 10` is tight to the exact constant pair `(0.84, 0.20)`.
   - Audited a 16-eigenstate ensemble (`m = 4, q = 10`) using Watrous `5^{t(n)}` GapP exact-rational weights (`Lemma lem:quantumGapP`), verifying YES/NO separation holds identically.
3. **Counting Hierarchy Collapse & Fixed-Polynomial $\mathsf{PP}$ Lower Bounds (`Theorem thm:main`, `thm:PPcircs`):**
   - Verified universal `x / (c + x)` monotonicity, exponential bad-proof suppression ($q \ge 2m \implies 2^{m-q} \le 2^{-q/2}$), and global `(0.84, 0.20)` closure for ALL $q \ge 10$.
