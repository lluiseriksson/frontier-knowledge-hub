# Causal Diffusion Language Models with Exact Likelihood Policy Optimization (`arXiv:2612.11346`)

- **Cycle:** `#1866` | **Contrib:** `#18377` | **Domain:** `cs.CL` (Computation & Language / Diffusion RL)
- **Paper:** *cd1: Reinforcing Causal Diffusion Language Models with Exact Likelihood Policy Optimization*, `arXiv:2612.11346`
- **Python Verifier:** [`verify_causal_dlm_exact_likelihood.py`](./verify_causal_dlm_exact_likelihood.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/CausalDlmExactLikelihood.lean`](./lean/CausalDlmExactLikelihood.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Sequential Commit Trajectory Likelihood Factorization (`Eq. traj-likelihood`):** For $T$ semi-autoregressive passes committing block subsets $\tau_1, \dots, \tau_T$ partitioning $\{1, \dots, L\}$, exact trajectory probability factors multiplicatively:
   $$\pi_\theta(o \mid q) = \prod_{t=1}^T \prod_{i \in \tau_t} \pi_\theta(x_i \mid q, x_{\tau_{<t}}).$$
2. **Single-Pass Causal Context Equivalence (`Eq. mask`, `Eq. one-pass`):** Under left-to-right monotonic block context $\mathcal{V}(m_i) = \{q\} \cup \{x_j : j \in \tau_{<t(i)}\} \cup \{m_j : j \in \tau_{t(i)}, j \le i\}$, every local mask conditional $p_\theta(x_i \mid \mathcal{V}(m_i)) = \pi_\theta(x_i \mid q, x_{\tau_{<t(i)}})$ reduces $T$-pass trajectory evaluation to $O(1)$ forward pass.
3. **Zero-Mean Advantage & Exact Block Budget Identities (`Eq. advantage`):** Group-relative advantages $\hat{A}_g = (r_g - \bar{r}) / \sigma_r$ sum identically to $\sum_{g=1}^G \hat{A}_g = 0$ over exact rational reward vectors.
