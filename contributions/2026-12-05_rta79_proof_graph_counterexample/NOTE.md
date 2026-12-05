# Counterexample to Kahrs–Smith Lemma 64 & Reopening of RTA-79 (`arXiv:2611.37976`)

- **Paper:** Moses Rahnama, *A counterexample to Lemma 64 of the Kahrs and Smith proof for RTA-79* (`arXiv:2611.37976`).
- **Core Rewriting & Verification Discovery:**
  1. **Refutation of Lemma 64 in Kahrs–Smith (FSCD 2016) & Reopening of RTA-79 (`thm:counterexample`):**
     RTA Problem 79 conjectures that every non-$\omega$-overlapping term rewriting system has unique normal forms ($\mathrm{UN}$). Kahrs and Smith's 2016 proof depends via Lemma 65 and Theorem 66 on Lemma 64 (*every complete targeted proof graph over a consistency invariant $\Downarrow_A$ is universal, $E_\rho = \Downarrow_A$*).
  2. **Explicit Three-Term Term-Coalgebra Counterexample:**
     Over the constructor-destructor signature $\{c, d\}$ and sole rule $R = \{d(x) \to x\}$, take
     $$A = \{t_0 = c,\ t_1 = d(c),\ t_2 = d(d(c))\}, \qquad \rho = \{(t_1, t_2)\}, \qquad q(t_0) = t_0,\ q(t_1) = q(t_2) = t_2.$$
     - **Least Fixed Point $\Downarrow_A$:** $\Downarrow_A = A^2$ (all $9$ ordered pairs), with destructor fibers $F(t_0) = \{t_0\}$ and $F(t_1) = F(t_2) = \{t_1, t_2\}$.
     - **Consistency Invariant Checked Across Every Constructor-Compatible Equivalence:** Every $u \xleftarrow{\epsilon} a \mathrel{\overline{E}} b \xrightarrow{\epsilon} v$ forces $u \mathrel{E} v \in \operatorname{CT}_A(E)$.
     - **Complete & Targeted Yet Non-Universal:** Adding any of the remaining $8$ ordered pairs violates determinism, acyclicity, grey-edge constraints ($\xrightarrow{\epsilon}_A \cup \overline{\Downarrow_A} \cup \widehat{E_\rho}$), or single-contraction reachability; yet $E_\rho = \{(t_0,t_0)\} \cup \{t_1,t_2\}^2 \neq A^2$ misses $(t_1, t_0)$.
  3. **Exact Failure Step & Repair:**
     In the proof of Lemma 64, lifting $(t_1, t_2) \in \overline{\Downarrow_A}$ to $(t_1, t_2) \in \overline{E_\rho}$ requires $(t_0, t_1) \in E_\rho$ — the exact root step under verification (circular fixpoint argument). Replacing the parent edge by $t_2 \to t_1 \to t_0$ restores universality $E_{\rho'} = A^2$.
- **Artifacts:**
  - Exhaustive finite-relation model checker: `verify_rta79_proof_graph_counterexample.py`
  - Zero-axiom Lean 4 formalization: `Rta79ProofGraphCounterexample.lean`
