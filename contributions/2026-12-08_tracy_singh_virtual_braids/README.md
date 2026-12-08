# Tracy–Singh Products, Cabling & Virtual Braid Representations (`arXiv:2612.11152`)

- **Paper:** *The Yang--Baxter Equation: Cabling, Tracy--Singh Products and Virtual Braid Representations* — Fabienne Chouraqui (`math.QA`, `math.GT`).
- **Core results verified:**
  1. **Tracy–Singh canonical block conjugation (`Proposition 2.6`):** With commutation matrix $K_{mn}(x \otimes y) = y \otimes x$, the canonical block Kronecker product satisfies $A \boxtimes B = (I_n \otimes K_{mn} \otimes I_m)(A \otimes B)(I_p \otimes K_{pq} \otimes I_q)$, conjugating $A \boxtimes B$ and $A \otimes B$ via permutation matrices.
  2. **Virtual braid representations & cabling circuits (`Theorem 4.5` & `Section 5`):** Iterated Tracy–Singh products $\boxtimes^f R$ share the representing circuit architecture of $f$-cabling $R^{(f)}$ with peripheral YBE gates replaced by flip operators $P$, giving a virtual cabling homomorphism whose representation on virtual braids is equivalent to tensor powers of the original representation; primitiveness of types $L_1 \otimes L_2$ and $(L_1 \otimes L_2)P$ is preserved under cabling.
  3. **Enhanced YBE virtual link invariants & $H_{1,4}$ odd writhe (`Theorem 6.x`):** Verified exact YBE, virtual Markov stabilization ($\operatorname{Tr}_2(R_{1,4}^{\pm 1}) = k^{\pm 1} I_2$, $\operatorname{Tr}_2(P) = I_2$), virtual exchange moves, virtual trefoil distinguishing $I_2(\sigma_1^{-1}\tau_1\sigma_1^{-1}) = 2k^2/(pq)$ from its mirror $2pq/k^2$ and the unknot $I_2(\tau_1) = 2$, and Kauffman odd-writhe matching.
- **Artifacts:**
  - Exact zero-float rational matrix verifier: [verify_tracy_singh_virtual_braids.py](./verify_tracy_singh_virtual_braids.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [TracySinghVirtualBraids.lean](./lean/TracySinghVirtualBraids.lean)
