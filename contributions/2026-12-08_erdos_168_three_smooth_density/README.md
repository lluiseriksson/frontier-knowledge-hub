# Exact Density Formula for Sets Without $\{n, 2n, 3n\}$ — Erdős Problem 168 (`arXiv:2612.11149`)

- **Paper:** *An exact formula for the density of sets without $\{n,2n,3n\}$* (`math.CO`, `math.NT`).
- **Core results verified:**
  1. **Exact staircase formula (`Theorem 1.1`):** On every $3$-smooth staircase $D_t = \{(a,b)\in\mathbb N^2 : 2^a 3^b \le t\}$, the minimum corner-hitting number equals $\tau(t) = g(t) = \min_{c\in\{0,1,2\}}(N_c(t) - \gamma_c(t))$, combining the Chung–Erdős–Graham bottom-row endpoint correction ($d_0 = 2$) with the sharp three-for-two exchange correction ($(d_0,d_1,d_2) = (1,2,2)$) resolving the $t=1536$ counterexample ($g(1536)=14 < 15$).
  2. **Explicit refutation of Graham–Spencer–Witsenhausen & Chung–Erdős–Graham table fixes:** Verified exact DP values for all $t \le 3000$, confirming $\tau(162) = 7$ ($v_{24}$, fixing CEG Table 2's $8$), $\tau(324) = 9$ ($v_{30}$, fixing GSW Table 1), first GSW failure at $v_{43} = 1296$ ($\tau = 13 < 14$), and first CEG failure at $v_{45} = 1536$ ($\tau = 14 < 15$).
  3. **Weighted corner packing dual certificates & exact rational density series (`Lemma 8.1`, `Theorem 1.2`):** Verified all $9$ Table 2 dual packings ($v \le 243$) and exact rational partial sum $\rho_V = 1 - \frac{1}{3}\sum_{v \le V}(g(v)-g(v-1))/v \in (0.800965, 0.800966)$ (`Fraction`).
- **Artifacts:**
  - Exact zero-float DP & rational series verifier: [verify_erdos_168_three_smooth_density.py](./verify_erdos_168_three_smooth_density.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [Erdos168ThreeSmoothDensity.lean](./lean/Erdos168ThreeSmoothDensity.lean)
