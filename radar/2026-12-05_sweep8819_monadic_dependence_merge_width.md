# Sweep #8819 — Monadic Dependence & Almost Bounded Partition Merge-Width (`arXiv:2611.06804`, Cycle #591)

- **Date:** 2026-12-05
- **Paper:** *Monadically Dependent Graph Classes Have Almost Bounded Merge-Width*, `arXiv:2611.06804` (`Finite Model Theory, Structural Graph Theory & Merging Hierarchies`)
- **Contribution:** [#8512 — `contributions/2026-12-05_monadic_dependence_merge_width/NOTE.md`](../contributions/2026-12-05_monadic_dependence_merge_width/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8849` | **Lemma ID:** `LEM-2026-12-05-333315950`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 534 exact checks PASS (`HALVING_SUM_CHECKS=57`, `HAUSSLER_R2_CHECKS=210`, `WELZL_R3_CHECKS=210`, `PROPAGATION_CHECKS=39`, `DEPTH_FRAC_CHECKS=18`); Lean 4.36.0 `MonadicDependenceMergeWidth.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `24c872cf9c3fb9b76815de34937794b77e0b648fc5c09359325cffda2fdc7e80`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Structural Characterization (`arXiv:2611.06804`):** Monadically dependent graph classes have almost bounded partition merge-width across every radius $r \ge 1$ using $m \le 1 + \log_2 n$ halving partitions.
**Damping Rules `(R1)-(R3)` & Propagation (`Eq. 2.1`):** Crossing-edge pruning ($18\gamma+2$), Haussler packing ($\ell = 9\beta\gamma$), and online $\varepsilon$-net hitting ($k = 9c\gamma$) isolate $|S| \le |A \cup S|/3 \implies 2|S| \le |A|$, while radius-$r$ balls lift $m$ to $(m+1)^r$.
**Exact Formal Verification:** Proved 20 zero-axiom Lean 4 theorems alongside 534 zero-float Python checks (`HALVING_SUM_CHECKS=57`, `HAUSSLER_R2_CHECKS=210`, `WELZL_R3_CHECKS=210`, `PROPAGATION_CHECKS=39`, `DEPTH_FRAC_CHECKS=18`).
