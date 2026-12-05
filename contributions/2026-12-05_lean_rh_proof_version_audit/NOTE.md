# Cycle #562 — Pruned or Rewritten? Tracing Declarations Across Three Versions of a 17-Million-Line Lean Proof of the Riemann Hypothesis

- **arXiv:** [`2611.38669`](https://arxiv.org/abs/2611.38669) ([cs.AI] / [cs.SE] / [cs.LO])
- **Authors:** Kunihiko Takamatsu et al. (Institute of Science Tokyo, University of Tokyo, etc.)
- **Domain:** Formal Verification Artifact Analysis / Lean 4 / Dependency Graphs / Program Slicing
- **Slug:** `lean_rh_proof_version_audit`

## Paper Summary & Quantitative Cross-Audit

Takamatsu et al. compare the three November 2026 Lean 4 Riemann Hypothesis developments—`(1)` original release `40e56bab02` (175,187 files, 17,374,215 lines), `(2)` volunteer consolidation `e497a66` on Lean v4.36.0 (47,885 modules, 14,583,569 lines, 871,784 real declarations), and `(3)` community main rewrite `3b68810` on Lean v4.37.0-rc1 (802 files, 478,591 lines, 26,019 real declarations)—using compiled `.olean` forward/reverse indexes (`D`/`U`/`S`) and 16.0M declaration-level dependency edges (`E`):

1. **Rewriting vs. Pruning Separation (`Tabs. 1–4`, `Sec. 4.2`–`4.4`):**
   - Verified every table partition across all 4 mapping/usage/pruning tables to exact integer conservation: strict counterparts (`A+B+C40`) connect 76.05% (`804,569 / 1,057,984`) of `(1)` to 92.26% (`804,327 / 871,784`, or 99.47% adding `62,797` `Ap` structure items) of `(2)`, whereas between `(2)` and `(3)` only **47 of 26,018 declarations (0.181%)** match (`9` challenge statement/theorem headers + `36` category B + `2` category C40; dropping statements $<20$ chars leaves just `15` informative matches).
   - Verified the pruning lower bound (`Tab. 4`): `826,654` of `871,784` declarations in `(2)` (`94.8%`) are BFS-reachable from the 5 `Main` theorems, spanning `10,432,860` of `10,737,061` declaration lines (`97.17%`). Deleting all `45,130` unreachable declarations removes at most `304,201` lines (`2.83%`), leaving a `10,154,662`-line gap (`97.33%`) between reachable `(2)` and condensed `(3)` (`278,198` declaration lines = `2.67%` / `1/37.5`).
2. **Usage Profiles, Invisible Compiled Dependencies & Module Layering (`Tabs. 3, 5`, `Sec. 4.5`, `Sec. 5.4`):**
   - Reconciled all cross-section totals: dropped category-N declarations (`840,398` = `388,632 + 436,041 + 15,725`) closely mirror whole-branch `(2)` shares (`46.2%/51.9%/1.87%` vs `47.9%/50.3%/1.84%`); true-zero breakdown in `(3)` (`326 = 322 unreachable + 3 Main + 1 non-graph` and `326 = 114 tried [69 missing-id + 42 other-fail + 3 passed] + 146 unlocated + 66 untried`).
   - Verified external library sums (`69,633 = 66,292 + 3,258 + 66 + 1 + 16 = 26,599 + 43,034`; `32,220 = 29,594 + 2,192 + 21 + 1 + 412 = 26,599 + 5,621`) and DAG topological stratification (`New` $\to$ `Lib` `30,086` uses, `Lib` $\to$ `New` $= 0$).

## Verification Artifacts

- [`LeanRhProofVersionAudit.lean`](LeanRhProofVersionAudit.lean): 20 zero-axiom constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`) verifying every table balance in `2611.38669` (`Tab. 2–5`, external constants, true-zero partition `326 = 114 + 146 + 66`), abstract BFS pruning monotonicity (`reachable <= total` implies deleting unreachable preserves all reachable spans), auxiliary-root quotient invariance, and topological DAG ordering (`Lib -> New = 0`).
- [`verify_lean_rh_proof_version_audit.py`](verify_lean_rh_proof_version_audit.py): Pure-stdlib exact `int` + `Fraction` audit (`python3 -W error`, zero floats) re-verifying all totals/percentages/ratios across Tables 1–5 & text, plus running an executable synthetic declaration-graph slicer (BFS reachability, root-folding, strict textual matching `A/B/C40/C/E/N`, and acyclic `New -> Lib` layering checks).
