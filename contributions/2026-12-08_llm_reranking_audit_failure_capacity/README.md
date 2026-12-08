# Cycle #2042 — LLM Reranking Public Audit Failure Capacity & Calibration Separation (`arXiv:2612.11532`)

- **Paper:** Zhen Zhang, Yanliang Huang, Wenyuan Wu, Peng Xie, Amr Alanwar, *Detection Is Not Protection: What Public Audits Certify After LLM Reranking*, [`arXiv:2612.11532`](https://arxiv.org/abs/2612.11532) (`cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_llm_reranking_audit_failure_capacity.py`](./verify_llm_reranking_audit_failure_capacity.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/LlmRerankingAuditFailureCapacity.lean`](./lean/LlmRerankingAuditFailureCapacity.lean)

## Verified Core Results
1. **Hall Failure-Capacity Criterion (`thm:failure-capacity`):** Exact verification that worst-case protection $L_T = \min_{q \in \mathcal{Q}_\Psi(r)} G(q)$ vanishes ($L_T = 0$) whenever $\rho(S) \le |\Gamma_0(S)|/n$ for every $S \subseteq \mathcal{B}$ under the public-audit LP constraint $\frac{1}{n}\sum_{x,i} w_{xi} \Psi(u_{xi}) = c$.
2. **Calibration–Protection Separation (`prop:calibration-protection`) & Audit-Rank Endpoint Bound (`thm:noise-inversion`):** Explicit construction of balanced pools of size $K = 2m + 1$ with candidate-level AUC $= 1 - \frac{1}{2(m+1)} \to 1$ while $L_T = 0$, alongside basic optimal fiber sparsity $\sum_x (|S_x|-1) \le \mathrm{rank}(\Psi)$.
