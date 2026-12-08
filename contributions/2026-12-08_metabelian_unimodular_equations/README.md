# 2612.10742 — Classification of Metabelian Groups via Unimodular Equations

- **Paper:** *Classification of metabelian groups via unimodular equations*, `arXiv:2612.10742`
- **Core Results Formalized & Verified:**
  1. **Module Reduction Lemma (`ModuleCriterion`)**: Every unimodular equation $x^{k_1 g_1} \cdots x^{k_m g_m} = a$ ($a \in A$, $\sum k_i = 1$) over an extension $1 \to A \to G \to B \to 1$ of abelian groups has a solution in $G$ (resp. in some metabelian overgroup) iff $x \circ (k_1 b_1 + \dots + k_m b_m) = a$ has a solution in $A_B$ (resp. in some $B$-module extending $A_B$), realized concretely inside the unrestricted wreath product $M \overline{\wr} B$.
  2. **Wreath Fixed-Point Solvability (`WreathLemma`)**: Whenever $H \le B$ has $p'$-torsion-free quotient $B/H$ and $D$ is divisible, any unimodular right-hand side $d \in \operatorname{Fix}(H)$ solves inside $\operatorname{Fix}(H) \cong D^{B/H}$ because $\sum k_i \bar{b}_i$ is a non-zero-divisor in $\mathbb{Z}_p(B/H)$.
  3. **Two-Prime Classification (`Criterion`)**: When $\operatorname{Tor}(B)$ has order $p^l q^r$ with distinct primes $p \ne q$, every unimodular equation over $G$ is metabelian-solvable iff $A_B = \operatorname{Fix}(B_p) + \operatorname{Fix}(B_q)$, verified over exact finite group-ring modules $A_B$ over $\mathbb{Z}/N\mathbb{Z}[C_{p^l} \times C_{q^r}]$ and explicit obstruction modules (`metabbad`)!
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_metabelian_unimodular_equations.py` -> exact `Fraction` / modular $\mathbb{Z}_p[B]$-module linear algebra (`RREF`), wreath embeddings, and $\operatorname{Fix}(B_p) + \operatorname{Fix}(B_q)$ rank criterion checks (`OVERALL: ALL PASS`).
  - `lean lean/MetabelianUnimodularEquations.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.
