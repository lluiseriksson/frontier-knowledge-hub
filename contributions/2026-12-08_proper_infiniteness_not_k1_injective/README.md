# Proper Infiniteness Does Not Imply $K_1$-Injectivity (`arXiv:2612.11305`)

- **Cycle:** `#1856` | **Contrib:** `#18367` | **Domain:** `math.OA` (Operator Algebras)
- **Paper:** *Proper infiniteness does not imply $K_1$-injectivity*, `arXiv:2612.11305`
- **Python Verifier:** [`verify_proper_infiniteness_not_k1_injective.py`](./verify_proper_infiniteness_not_k1_injective.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/ProperInfinitenessNotK1Injective.lean`](./lean/ProperInfinitenessNotK1Injective.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Separating Properly Infinite Unital Counterexamples (`Main`, `Cor. BRR`):** Explicit unital free-product Cuntz algebra $\mathcal{O}_\infty * \mathcal{O}_\infty$ and Toeplitz-extension free product $\mathcal{T}_2 * \mathcal{T}_2$ are properly infinite yet fail $K_1$-injectivity, breaking the BRR conjecture equivalence (`Thm. BRR`).
2. **$C(X)$-Bundle Obstruction Subsets (`Prop. fibers`):** For compact Hausdorff base $X$ and continuous bundle $A = \{f \in C([0,1], \mathcal{O}_\infty * \mathcal{O}_\infty) : f(0) \in \iota_1(\mathcal{O}_\infty), f(1) \in \iota_2(\mathcal{O}_\infty)\}$, non-proper-infiniteness despite properly infinite fibers isolates a nonempty closed obstruction set $F \subseteq X$ supporting a non-$K_1$-injective properly infinite quotient $D_F$.
3. **Cuntz-Isometry Matrix Algebra & $K_1$-Kernel Witness:** Exact verification of $2$-isometry orthogonal range decomposition ($s_1^* s_1 = 1$, $s_2^* s_2 = 1$, $s_1 s_1^* + s_2 s_2^* \le 1$), projective Cuntz relations $p \oplus p \sim p$ in $K_0$, and unitary block-diagonal lifts $U_1 \oplus U_2 \sim_h 1$ detecting nontrivial $K_1$ kernels.
