# Sweep #348 — Bootstrap Percolation Complexity Dichotomies: Resolution of Open Question #2 (With-Replacement Updates, Polynomial-Time Poisson-EGF Tree DP & Junction Obstruction) (`arXiv:2612.02322`)

- **Date (UTC):** 2026-12-02T16:07:26Z
- **Original author(s):** Rocco Ascone, Pedro Montealegre & Martín Ríos-Wilson ([arXiv:2612.02322](https://arxiv.org/abs/2612.02322))
- **Contribution:** `contributions/2026-12-02_bootstrap-percolation-open-question2-with-replacement-dichotomy-and-egf-dp` (#330)
- **Verification:** Python `0/0/0` (`8e006108e29e11b1`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Exact Decision Equivalence & Parsimonious Transfer for $\theta \ge 2$ and Majority:** proves by monotone idempotence that `Posi-Boot` with replacement is identical to `Posi-Boot` without replacement for all $t \le n$ (and $t > n \iff t = n$), and preserves exact counts at $t_{\min}$, transferring NP-completeness and `#P`-completeness for all $\theta \ge 2$ and majority directly to uniform with-replacement sampling.
  - **Exact Polynomial-Time Poisson-EGF Tree-DP Algorithm Extending `thm:threshold_fp` to With-Replacement Updates:** proves via $s = \max(s_1, s_2)$ that Lemma `lem:gatopred`'s inclusion-exclusion identity holds identically despite repeated updates of $v$, and solves $F_u' + F_u = \prod_{w \in \mathrm{ch}(u)} F_w$ in the finite basis $\{(y^r/r!) e^{-jy}\}$ ($\le (|T|+1)^2$ exact rational terms, polynomial bit-length $O(|T|^2\log|T|)$) to extract $\alpha^{\mathrm{repl}}(T, v, t) = t![y^t](e^{ny}F_v(y))$ in exact polynomial time.
  - **Sharp Algebraic Obstruction to `lem:modular-extraction` at $\theta = 1$:** certifies on the authors' own Example 1 that repeating shared junction vertex $b$ once shifts support size $4p - 1 \to 4p$ and creates a universal nonzero residue $\binom{3p}{p} \equiv 3 \pmod p$ ($p \in \{5, 7, 11, 13\}$), explaining why injective modular extraction fails with replacement.
