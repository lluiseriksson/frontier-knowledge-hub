# Nearly Optimal Negation Bounds for Monotone Boolean Functions (`arXiv:2612.00464`): Complete Constructive Lean 4 Formalization of Lemmas `lem:amplification` & `lem:generalized-amplification`

- **Original Paper:** Gülce Kardeş, *"Nearly Optimal Negation Bounds for Monotone Boolean Functions"*, [arXiv:2612.00464](https://arxiv.org/abs/2612.00464) (2026) (resolving Jukna 2004; using Rao 2026 bipartite matching monotone lower bound).
- **Attribution & Scope:** The recursive majority-tree amplification $T_0 = h$, $T_{j+1}(X,Y,Z) = \mathrm{Maj}_3(T_j(X), T_j(Y), h(Z))$, its generalized form $U_j(X,Y,Z) = \mathrm{Maj}_3(T_{j-1}(X), T_{j-1}(Y), H(Z))$, and the first-NOT-gate elimination theorems `lem:amplification` and `lem:generalized-amplification` are due to Gülce Kardeş (`arXiv:2612.00464`). Our contribution is a complete, constructive, zero-`Classical.choice` Lean 4.36.0 formalization of BOTH amplification lemmas for ALL $j \in \mathbb{N}$ (using `[propext]` ONLY on the two main amplification proofs, ZERO `Quot.sound` and ZERO `Classical.choice`!) together with a zero-float Python exhaustive first-NOT elimination simulation.

## Verified Results

1. **Exact Block-Count Law (`blockCount_closed_form`):**
   Constructively proves $b_0 = 1$, $b_{j+1} = 2 b_j + 1 \implies b_j + 1 = 2^{j+1}$ for ALL $j \in \mathbb{N}$.
2. **Zero-Axiom $\mathrm{Maj}_3$ Restriction & Monotonicity Identities (`maj3_restrictions_and_monotone`):**
   Kernel-verified (`does not depend on any axioms`) identities $\mathrm{Maj}_3(1,0,c) = c$, $\mathrm{Maj}_3(1,b,0) = b$, $\mathrm{Maj}_3(a,0,1) = a$, and full coordinatewise monotonicity.
3. **Complete Constructive Proof of Lemma `lem:amplification` (`lem_amplification_full`):**
   Proves by induction on $j \in \mathbb{N}$ (using ONLY `[propext]`!) that for any nonconstant monotone seed $h$ ($h(\mathbf{0})=0, h(\mathbf{1})=1$) and any negation-limited circuit model supporting first-NOT-gate topological splitting, $L_{\le j}(T_j) \ge L_{\le 0}(h)$.
4. **Complete Constructive Proof of Lemma `lem:generalized-amplification` (`lem_generalized_amplification_full`):**
   Proves (using ONLY `[propext]`!) that $U_{j+1}(X,Y,Z) = \mathrm{Maj}_3(T_j(X), T_j(Y), H(Z))$ satisfies $L_{\le j+1}(U_{j+1}) \ge \min\{L_{\le 0}(h), L_{\le 0}(H)\}$ for every $j \in \mathbb{N}$.
5. **Exhaustive First-NOT Elimination Audit (`verify_monotone_negation_amplification.py`):**
   Verifies block counts `j = 0..30`, full 64-input monotonicity of $T_1$ for $h = \mathrm{AND}_2$, and concrete first-NOT-gate elimination on all `93/93` disagreeing monotone functions (out of `98`) for both $T_1$ (`lem:amplification`) and $U_1$ (`lem:generalized-amplification`).

## Reproducibility

- **Python (`0/0/0` AST audit):**
  ```bash
  python -W error src/verify_monotone_negation_amplification.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `1` axiom-free, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/MonotoneNegationAmplification.lean
  ```
