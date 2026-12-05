# Sweep #8842 — Strong Lyndon Interpolation for Bridge-Free Grammar Logics (`arXiv:2611.16481`, Cycle #614)

- **Date:** 2026-12-05
- **Paper:** *Strong Lyndon Interpolation for Multi-Modal Logics with Converses: A Constructive Approach with Tree Sequents*, `arXiv:2611.16481` (`Modal Proof Theory, Tree Sequents & Strong Lyndon Interpolation`)
- **Contribution:** [#8535 — `contributions/2026-12-05_bridge_free_grammar_strong_lip/NOTE.md`](../contributions/2026-12-05_bridge_free_grammar_strong_lip/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8872` | **Lemma ID:** `LEM-2026-12-05-333315973`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 52 exact orthogonal De Morgan, tripartite-signature, and box-interpolant checks PASS (`ORTHOGONAL_DE_MORGAN_CHECKS`, `TRIPARTITE_SIGNATURE_CHECKS`, `BOX_INTERPOLANT_CHECKS`); Lean 4.36.0 `BridgeFreeGrammarStrongLip.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `6255cf1ddbe46628fe7523ec070d89d6c755f910d270bde861ceb2860cce2db7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Strong Lyndon Interpolation for Bridge-Free Grammar Logics (`sec:main-theorem`):** Enforces both polarity preservation ($\sigma^\pm(I) \subseteq \sigma^\pm(A)\cap\sigma^\pm(B)$) and strong modal-signature confinement ($\sigma^{\mathcal A}(I) \subseteq \sigma^{\mathcal A}(A)\cap\sigma^{\mathcal A}(B)$) across converses, seriality, and S5$_n$ combinations.
**Tripartite Sequent Partitions & Orthogonal Duality (`def:orthogonal`, `def:box-interpolant`):** Isolates private labels $V_1, V_2$ from common $V_C$ to block private modal leaks (`[y]` exclusion) and certifies orthogonal polarity swaps with Cartesian cardinality $|\mathcal I^\perp|=\prod_i |\Sigma_i|$.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 52 exact Boolean-duality and tripartite signature checks.
