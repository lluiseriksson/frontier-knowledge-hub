# arXiv:2608.26300 — Coordinate-Deletion Bundles from Composition Algebras

- **Author:** M. Palaisti
- **Domain:** `math.KT` / `math.AT` (`K-Theory and Homology`)
- **Theorem Count Added:** 20 (Standalone Lean 4.36.0, zero axioms beyond standard core)

## Core Construction & Results
For each real composition division algebra $D \in \{\mathbb{C}, \mathbb{H}, \mathbb{O}\}$ ($d \in \{2, 4, 8\}$), deleting the $i$-th homogeneous coordinate on the standard affine chart $U_i \subset \mathbb{RP}^d$ determines $q_i \in D$ and left-multiplication matrix $M(q_i) \in \mathrm{GL}_d(\mathbb{R})$. Setting $g_{ij} = M(q_i) M(q_j)^{-1}$ defines an associative $\mathrm{GL}_d(\mathbb{R})$ Cech cocycle even for the non-associative octonions.
- **Punctured trivialization & Hopf defects:** Away from the $d+1$ coordinate points $P_0, \dots, P_d$, $M_i^{-1}$ trivializes $E_D|_X$, with local clutching maps $S^{d-1} \to \mathrm{SO}(d), u \mapsto L_u$ realizing the complex, quaternionic, and octonionic Hopf defects.
- **Characteristic classes & cancellation:** Nondegenerate section zeros at $\{P_0,\dots,P_d\}$ ($d+1$ odd) force $w_d(E_D) = x^d \neq 0$, $w(E_D) = 1 + x^d$, $[E_D] - d = d([\gamma] - 1)$ in $\widetilde{KO}(\mathbb{RP}^d) \cong \mathbb{Z}/2^{\phi(d)}$, and Euler-class cancellation yields $E_D \cong \gamma^{\oplus d}$.
