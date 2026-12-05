# Sweep #8816 — Rigidity of Ordinal Spaces & Sorgenfrey Plane Counterexample (`arXiv:2611.25698`, Cycle #588)

- **Date:** 2026-12-05
- **Paper:** *Rigidity of ordinal spaces*, `arXiv:2611.25698` (`Set-Theoretic Topology & Combinatorial Coherent Families`)
- **Contribution:** [#8509 — `contributions/2026-12-05_rigidity_ordinal_spaces/NOTE.md`](../contributions/2026-12-05_rigidity_ordinal_spaces/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8846` | **Lemma ID:** `LEM-2026-12-05-333315947`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 128 exact checks PASS (`COCYCLE_PARITY_CHECKS=84`, `DECOMP_SORGENFREY_CHECKS=44`); Lean 4.36.0 `RigidityOrdinalSpaces.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `a4eb855a875ad8ee36a5b8a6f9f1deaf98dd7c3afb3a2368d8efe890602280eb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Sorgenfrey Plane Counterexample (`Theorem 3.2`, `Corollary 3.3`):** Although $S$ is rigid and $S \times S$ is strongly zero-dimensional, $R_2(S \times S)$ fails in $\mathsf{ZF}$ via dyadic clopen annulus parity $a_t(z) = n \bmod 2$.
**Coherent-Family Equivalence (`Theorem 5.1`, `Proposition 5.5`):** For limit ordinals $\alpha$ in $\mathsf{ZFC}$, $\alpha$ rigid $\iff R_2(\alpha) \iff \mathrm{CU}_2(\alpha) \iff \operatorname{cf}(\alpha)$ rigid, making $\omega_1$ non-rigid in $\mathsf{ZFC}$ yet rigid under $\mathsf{AD} + V=L(\mathbb{R})$ (`Theorem 4.3`).
**Exact Finite Reductions Verified:** Formalized 20 zero-axiom Lean 4 theorems plus 128 zero-float Python checks (`COCYCLE_PARITY_CHECKS=84`, `DECOMP_SORGENFREY_CHECKS=44`) covering the symmetric-difference parity coboundary and $2^m$ finite packing.
