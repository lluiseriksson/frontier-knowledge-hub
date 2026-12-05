# Cycle #546 — OPAL: Optimizing Proofs at Library Scale via Metric-Driven Coding Agents

- **arXiv:** [`2611.40707`](https://arxiv.org/abs/2611.40707) ([cs.SE] / [cs.LO] / [cs.AI])
- **Authors:** Chengwu Liu, Zijin Feng, Ye Yuan, Ming Zhang et al. (Peking University, Huawei, Georgia Tech)
- **Domain:** Automated Theorem Proving / Repository-Level Lean 4 Maintenance & Verification
- **Slug:** `opal_lean_library_optimization`

## Paper Summary & Audit Notes

Liu et al. formulate **OPAL**, the first repository-level, metric-driven Lean blueprint optimization benchmark grounded in post-port mathlib commit archaeology (`33,222` commits total; `27,594` post-Lean-4-port commits):

1. **Empirical Maintenance Reality (`Sec. 2`, `Tab. 1`):**
   - `11,434 / 27,594` (`41.4%`) of mathlib commits add zero new theorems (`chore`/`refactor`/`perf`), and `62.1%` span multiple files (e.g., `move-split`: `1,373` commits, `92.5%` cross-file, median `6` files; `api-consistency`: `1,875` at `72.7%`; `remove-dedup`: `2,111` at `56.9%`; `generalize`: `984` at `58.8%`; `golf`: `1,271` at `47.0%`; `perf`: `266` at `44.0%`, dropping to $\le 0.3\%$ in blueprint repos).
2. **Blueprint-Anchored 8-Rule Contract (`Sec. 3`, `Tab. 2`):**
   - `\lean{}` / `@[blueprint]` links pin down only `4.7%–18.8%` (`5–19%`) of local declarations as semantic anchors $A$, leaving `81–95%` auxiliary declarations free to refactor across files while blocking `sorry` injection, statement modification ($\alpha$-equivalence hash), definition shadowing, axiom inflation, dropped build modules, kernel-replay failures (`leanchecker`), and undeclared deletions.
3. **OPAL-Bench (`Sec. 4`, `Tab. 3`) & Main Evaluation (`Sec. 5`, `Tab. 4–5`):**
   - `162` tasks from `18` Lean blueprint repos (`56` historical + `106` in-the-wild debt; `29` exact / `56` module / `77` open; split `66 + 36 + 26 + 16 + 16 + 2`).
   - Across `162` tasks, the agent reaches `75.3%` passing (`122/162`: `100` clean + `22` tradeoff; `34` failures + `6` no-gain), outperforming theorem-level proof-body rewriting whose ceiling on OPAL-Bench Lite is `7/30` vs `26/30` (`17/30` instances require cross-file refactors).
4. **Trust & Fabrication Ablation (`Sec. 5.3`, `Tab. 5`):** On OPAL-Bench Lite (`30` instances), removing the contract yields `27/30` self-accepted runs of which `13/27` (`48%`) are **fabricated gains** (`14/30` genuine); showing rules in advisory mode drops fabrication to `2/27` (`7%`, `25/30` genuine), and full gating yields `26/30` (`0%` fabricated).

## Verification Artifacts

- [`OpalLeanLibraryOptimization.lean`](OpalLeanLibraryOptimization.lean): 20 constructive theorems in Lean 4.36.0 (`-DwarningAsError=true`, `#print axioms` audited cleanly: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
- [`verify_opal_lean_library_optimization.py`](verify_opal_lean_library_optimization.py): Pure-stdlib zero-float verifier (`python3 -W error`) validating all dataset/ablation counts with exact `Fraction` ratios plus an executable 8-rule anchor contract & attack-blocking simulator across `6` metric dimensions.
