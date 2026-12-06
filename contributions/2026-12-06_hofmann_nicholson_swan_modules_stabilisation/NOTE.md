# Non-Free Stably Free Swan Modules and Single Stabilisation (`arXiv:2507.21975`, Cycle #1067)

- **Paper:** *Swan modules and homotopy types after a single stabilisation*, Tommy Hofmann and John Nicholson (`arXiv:2507.21975`).
- **Core Results:**
  1. **Resolution of Wall's Problem A4 (Thm. A):** Over the quaternion group $Q_{56}$ (which has periodic cohomology), the Swan module $(N, 15) \le \mathbb{Z}Q_{56}$ is stably free yet non-free.
  2. **Failure of Single Stabilisation (Thm. B):** In every dimension $n \equiv 3 \pmod 4$, taking $X = S^n/Q_{56}$ and $Y = X_{15}$ produces finite $n$-complexes with $X \vee 2S^n \simeq_s Y \vee 2S^n$ yet $X \vee S^n \not\simeq Y \vee S^n$, answering Dyer's question.
  3. **Periodic Cohomology vs Free Periodicity (Thm. C):** For $k \equiv 4 \pmod 8$, $G = Q(16,5,1)$ admits $\theta \in \Aut(G)$ with $(N, \psi_k(\theta)) = (N,9)$ non-stably free, giving a short proof that $G$ lacks free period $k$.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_hofmann_nicholson_swan_modules_stabilisation.py`) + 20-theorem constructive Lean 4.36.0 proof (`HofmannNicholsonSwanModulesStabilisation.lean`, `0 Classical.choice`, `0 sorry`).
