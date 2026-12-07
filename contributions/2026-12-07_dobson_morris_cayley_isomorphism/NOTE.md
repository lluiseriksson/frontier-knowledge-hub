# Using a new class of group closure on the Cayley Isomorphism problem (arXiv:2612.07956)

- **Authors:** Ted Dobson, Joy Morris (`math.GR`, `math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_dobson_morris_cayley_isomorphism.py](verify_dobson_morris_cayley_isomorphism.py) — `22/22` exact permutation-group, block-system, wreath-stabilizer, and centralizer checks pass (`CERT_SHA256=adc026855a9f7e248fef37a6ccb3ff29eebebb151e68350bc7c76d5396f79df3`).
  - Verifies Lemma `lem:normal intersections` across $D_{2n}$ ($n=6,10,12,15$): block sizes match divisors of $n$, closed under $\gcd$ and $\operatorname{lcm}$, with every block system normal.
  - Verifies Lemma `lem:solvable blocks` contrasting $C_2 \wr C_3$ (order $24$, missing size-$3$ blocks, $>1$ regular $C_6$) vs $D_{12}$ (size $2$ & $3$ blocks present, unique regular $C_6$), wreath stabilizers $\operatorname{WStab}_G(B)$ and $\mathcal{B}$-fixer system $\mathcal{E}$ (`lem:p central`), and almost square-free integers $n \in \{k, 2k\}$.
- **Lean 4.36.0 kernel:** [DobsonMorrisCayleyIsomorphism.lean](lean/DobsonMorrisCayleyIsomorphism.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
