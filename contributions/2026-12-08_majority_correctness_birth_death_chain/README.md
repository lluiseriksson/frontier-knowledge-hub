# Cycle #2044 — Majority Correctness Birth–Death Chain & Detailed Balance (`arXiv:2612.11534`)

- **Paper:** Dan Braha, Marcus A.M. de Aguiar, *The Calculus of Majority Correctness under Organized Influence and Peer Communication*, [`arXiv:2612.11534`](https://arxiv.org/abs/2612.11534) (`physics.soc-ph`, `econ.TH`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_majority_correctness_birth_death_chain.py`](./verify_majority_correctness_birth_death_chain.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/MajorityCorrectnessBirthDeathChain.lean`](./lean/MajorityCorrectnessBirthDeathChain.lean)

## Verified Core Results
1. **Birth–Death Markov Detailed Balance & Exact Stationary Law (`thm:stationary-binary-contrarian`, `eq:P_up_contrarian`):** Exact rational checks over finite voter populations $n = 2s+1$, computing explicit birth/death transition probabilities $P_{k,k+1}, P_{k,k-1}$, solving $\pi_k P_{k,k+1} = \pi_{k+1} P_{k+1,k}$ exactly, and verifying the closed-form stationary distribution $\sum_{k=0}^n \pi_k = 1$ (reducing identically to $\mathrm{Binomial}(n, 1/2)$ when $\alpha_1 = \alpha_2$ and $r = 1/2$ or symmetric neutral bias).
2. **Condorcet Odd-Population Majority Correctness (`thm:majority-complete-finite`):** Exact computation of stationary majority correctness $M_n = \sum_{k = s+1}^{2s+1} \pi_k$ verifying exact half-symmetry $M_n = 1/2$ at neutral symmetric parameters and strict majority amplification ($M_n > p = \mathbb{E}[X]/n > 1/2$) under positive informed zealotry $\alpha_1 > \alpha_2$ with conformist imitation.
