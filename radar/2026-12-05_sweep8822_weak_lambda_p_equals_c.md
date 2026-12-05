# Sweep #8822 — Weak Lambda-Set Not Lambda Under p = c (Hindman Separation) (`arXiv:2611.06312`, Cycle #594)

- **Date:** 2026-12-05
- **Paper:** *A Weak Lambda-Set That Is Not a Lambda-Set under p = c*, `arXiv:2611.06312` (`Set-Theoretic Topology, Cardinal Invariants & Combinatorics`)
- **Contribution:** [#8515 — `contributions/2026-12-05_weak_lambda_p_equals_c/NOTE.md`](../contributions/2026-12-05_weak_lambda_p_equals_c/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8852` | **Lemma ID:** `LEM-2026-12-05-333315953`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 284 exact checks PASS (`BLOCK_CONDENSATION_CHECKS=11`, `ENUM_PARTITION_CHECKS=252`, `SPARSE_OFFSET_CHECKS=6`, `DISJOINTIFY_CHECKS=15`); Lean 4.36.0 `WeakLambdaPEqualsC.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `8a3d3f5f7aa0250234a7c93e89039cc82352f11d022fd531bff9255be19643f7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Consistency Resolution (`Theorem thm:main`, `Corollary cor:MA`):** Under $\mathfrak{p} = \mathfrak{c}$ (hence compatible with $\neg\mathrm{CH}$), constructed $X = \mathrm{Fin} \cup S \subseteq 2^\omega$ where every two disjoint countable subsets admit a relative $\Delta^0_2$ separator, yet $\mathrm{Fin}$ fails relative $G_\delta$ (`Lemma lem:finite-test`).
**Finite-Unions & Enumeration Mechanics (`Lemmas lem:sep`, `lem:pdiag`, `lem:sparse`, `lem:strict`, `lem:initial`):** Hindman's finite-unions theorem lifts any $2$-coloring of $\mathrm{Fin}$ to an $F_\sigma$ partition of $D(B)$, while odd-index discard $|x_\beta \setminus x_\alpha| = \aleph_0$ gives $e_B(n) < e_A(n)$ via counting gaps.
**Exact Finite Combinatorics Verified:** Formalized 20 zero-axiom Lean 4 theorems alongside 284 Python checks covering cumulative sparse block offsets, counting-gap monotonicity, disjointification covers, and initial/tail $\Delta^0_2$ partitioning.
