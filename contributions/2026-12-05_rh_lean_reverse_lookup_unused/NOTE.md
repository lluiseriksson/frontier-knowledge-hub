# arXiv:2611.37167 — Reverse Lookup Against the Compiled Index in the RH Lean 4 Archive

- **Paper**: *"Not Used Elsewhere" Is Not "Unused" in a Lean Formalization of the Riemann Hypothesis: Reverse Lookup Against the Compiled Index, Based on Eduinformatics* (K. Takamatsu, K. Murakami, S. Matsumoto, T. Akiyama, S. Matsumoto, K. Kunida, S. Takahashi, T. Matsuo, S. Hirokawa, K. Tsuruta, R. Kozaki, S. Nishida, K. Takamatsu, F. Lumban Gaol, M. Mori, 2026).
- **Target artifact**: `rohanarun/riemann-hypothesis`, branch `opt/collapse-and-consolidate-4.36`, commit `e497a66` (25 Nov 2026, 17:55 UTC) + pre-consolidation comparison commit `40e56bab02` (`174,793` `.lean` files).

## 1. Key Findings & Exact Quantitative Measurements

1. **Compiled Index Coverage & False-Zero Rate**:
   - Covered modules: `47,780 / 47,885` (`105` remaining declare nothing of the proof: `104` import-only modules + `Challenge` with 3 definitions).
   - Real root declarations (`_private.M.0.` + compiler auxiliaries `_proof_k`, `_simp_k`, `match_k`, `eq_def`, `rec`, `casesOn`, etc., folded to parent root): `871,784`.
   - Zero cross-file use (`no U row`): `454,574` declarations (`52.14%`), leaving `417,210` cross-file used.
   - Among those `454,574`, **`438,545` (`96.47% ~ 96.5%`) are used inside their own file (`S` rows)** (of which `60,349`, `13.8%`, are `private`), and only **`16,029` (`1.84% ~ 1.8%` of all real declarations)** have zero recorded kernel-term uses.
   - Sensitivity to auxiliary-folding heuristic: `95.8%` (narrower rule) to `96.7%` (broader rule).

2. **Pre-Consolidation File Partition Test (T. Akiyama invariance check)**:
   - Holding the compiled `e497a66` use relation fixed and restoring the pre-consolidation partition `40e56bab02` (`174,793` files; `99.47%` = `452,153` zero-cross declarations mapped; `99.985%` agreement between source parse and `-- bundled from` markers):
     - False-zero share under current partition: `437,349 / 452,153 = 96.73%`.
     - False-zero share under old partition: `437,138 / 451,942 = 96.72%`.
     - Cross-file flips under old partition: only `211 / 437,349 = 0.048%` (hard upper bound `931`, `0.21%`; `0.51%` across all mapping variants; deleted-wrapper name sensitivity `2,843`, `0.65%`, `96.83%`).
   - **Conclusion**: Helper lemmas already resided inside the files of their callers before PR `#120` bundling; omitting same-file uses ($q_{\text{same}} = 0$) causes structural failure of cross-file deletion heuristics regardless of module granularity.

3. **Capture--Recapture Algebraic Identity (`eq:lp-identity`, Table `tab:cr`)**:
   - Sample: `1,000` random covered modules (seed `20261126`), `C = 88,003` compiled `(module, root_decl)` uses (`74,660` cross-file + `13,343` same-file).
   - When the complete compiled index $C$ serves as both Capture 1 and ground truth, and a text matcher proposes $T$ pairs of which $M \le \min(C, T)$ are true matches ($M > 0$):
     $$\frac{\hat N_{\mathrm{LP}}}{C} = \frac{T}{M} = \frac{1}{\mathrm{precision}}, \qquad \hat N_{\mathrm{LP}} - \hat N_{\mathrm{C}} = \frac{(C - M)(T - M)}{M(M+1)} \ge 0.$$
   - Recall $M/C$ cancels identically from Lincoln--Petersen ratio and only affects the tiny Chapman bias correction ($\le 1.56 \times 10^{-5}$ for Table `tab:cr`).
   - Stratification necessity: Matcher A recall is `97.3%` (`12,988 / 13,343`) same-file vs. `16.1%` (`12,025 / 74,660`) cross-file; pooled ratio `1.12` misrepresents both regimes.
   - Elaboration/syntax blind spot: Even Matcher C (`open` + `namespace`) misses `40,949 = 74,660 - 33,711` cross-file kernel uses (instances, coercions, notations, generated declarations).

4. **Case Studies & Safe-Deletion Protocol**:
   - PR `#1416 -> #1417`: text search skipped dot notation (`V.thZero`), breaking 5 modules; `6/8` deletions reverted in 3 min.
   - PR `#1420 -> #1425`: stale working-tree edit to `IsUnitaryOfOrder.lean` + shared-proof-term abstraction `etaAlg._proof_1` edge case.
   - Safe deletion requires: (i) compiled-index zero cross-file **and** same-file kernel uses, (ii) head-fresh index / commit delta check, and (iii) local build (essential because `rfl` lemmas used by `simp`/`dsimp` leave no constant reference in elaborated proof terms).

## 2. Cross-Node Synthesis
- **Direct companion to Cycle #567 (`2611.39024`) and Cycle #570 (`2611.37742`)**: All three inspect structural properties of Lean 4.36 repositories at `.olean`/kernel granularity (7-checker verification + AArch64 runtime, ProofVMM DAG completeness/Totalisation audit, and reverse-lookup dead-code pruning safety).
- **Operational safeguard for Antigravity Lean agents**: Never infer dead-code status from cross-file `grep` or even cross-file `.olean` imports; always fold compiler-generated auxiliaries and check same-file kernel term references plus `simp`-only `rfl` lemmas via full `lake build`.
