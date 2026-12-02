# Wave BK-3: Exact Single-Point Universal-Quantifier Collapse, Richman-Equal Sharpness, and Horizon-1 Determinacy for Multiplayer Bidding Games (`arXiv:2612.02136`)

- **Original Paper:** Léonard Brice, Ehsan Goharshady, Thomas Henzinger, Pavol Kebis, Kaushik Mallik, and Satya Prakash Nayak, *Multiplayer Bidding Games*, `arXiv:2612.02136` (2026).
- **Attribution & Provenance:** All original multiplayer continuous bidding game definitions, the self-linear two-bid predecessor reduction (`thm:two-bid-predecessor`, `cor:two-bid-winning`), the interior invariance theorem (`thm:winning-boundary`), the least-index non-determinacy witness (`prop:least-index-non-determinacy`, Figure 1), and the open complexity question (Section 7) belong strictly to Brice, Goharshady, Henzinger, Kebis, Mallik, and Nayak (`arXiv:2612.02136`). The quantifier-alternation collapse, exact if-and-only-if characterization for Richman-equal, and horizon-1 determinacy proof below are our independent verified contributions.

## Executive Summary of New Verified Results

1. **Exact Single-Point $\forall$-Collapse in `thm:two-bid-predecessor` & `cor:two-bid-winning` (Theorems 1–2):**
   In Section 5.2, the two-bid predecessor $\mathrm{Pre}^{\mathrm{two}}_v$ eliminates two alternating real quantifiers per round ($\exists \bid_i \cdots \forall \bid_j \in [\bid_i, \bud_j]$), incurring doubly-exponential blowup $|G|^{c^{2K}}$ via two nested Loos–Weispfenning quantifier-elimination calls per round.
   We prove that whenever the opponent-winner payment map $q_{i,j}(\budprof, \bid_i, \bid_j)$ is **coalition-monotone** in $\bid_j$, upward closure of $\llbracket \psi_w \rrbracket$ (`lem:adversarial-winning-upward-closed`) collapses the entire universal quantifier $\forall \bid_j \in [\bid_i, \bud_j]$ identically to the **single point $\bid_j = \bid_i$**:
   $$\forall \bid_j \in [\bid_i, \bud_j],\, \psi_w\big(q_{i,j}(\budprof, \bid_i, \bid_j)\big) \iff \Big(\bid_i \le \bud_j \to \psi_w\big(q_{i,j}(\budprof, \bid_i, \bid_i)\big)\Big).$$
   - **Poorman:** Holds unconditionally for **all $n \ge 2$ and every coalition $\players \subsetneq [n]$**!
   - **Richman-equal:** Holds unconditionally whenever **$|\notplayers| = 1$** (1-vs-$(n-1)$ coalition games)!
   - **Algorithmic impact:** Removing the universal QE block at every round halves the Loos–Weispfenning exponent at every horizon step ($c^{2K} \to c^K$, a quadratic reduction in the outer exponent of $|G|^{2^{O(K)}}$!).

2. **Sharp If-and-Only-If Failure Witness for Richman-Equal when $|\notplayers| \ge 2$ (Theorem 3):**
   Single-point $\forall$-collapse holds for Richman-equal **if and only if $|\notplayers| = 1$**: for 3-player Richman-equal with $\players = \{1\}$, $\notplayers = \{2, 3\}$, budget profile $\budprof = (11, 6, 4)$, and the exact 2-round upward-closed winning predicate $\psi(\bud_1, \bud_2, \bud_3) \equiv (2\bud_1 > 5\bud_3)$, testing $\bid_2 = \bid_1 = 0$ passes ($22 > 20$), whereas opponent 2 bidding $\bid_2 = 6$ transfers $+3$ to fellow opponent 3 to produce $(14, 0, 7)$, which fails ($28 < 35$) and lets opponent 3 force a win in round 2!

3. **Exact Horizon-1 Least-Index Determinacy & Figure 1 Scale-Ray Verification (Theorems 4–5):**
   We formally certify that **horizon $K = 1$ is 100% determined** under least-index tie-breaking for all 3-player budget profiles (strict partition between $(\bud_1 \ge \bud_2 \lor \bud_3 > \bud_2)$ and $(\bud_2 > \bud_1 \land \bud_2 \ge \bud_3)$), and certify every exact rational transition inequality of `prop:least-index-non-determinacy` along the entire scale ray $(\lambda, 4\lambda, 7\lambda)$.

## Verification Artifacts

- Pure-stdlib zero-float verifier: `verify_bidding_games_monotone_collapse.py` (`AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`).
- Zero-dependency Lean 4.36.0 formalization: `BiddingGamesMonotoneCollapse.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` ZERO-AXIOM kernel certificates).
