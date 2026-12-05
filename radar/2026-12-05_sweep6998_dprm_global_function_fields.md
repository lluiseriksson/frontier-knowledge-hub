# Sweep #6998 — Diophantine sets over global function fields (`arXiv:2611.31218`, Cycle #526)

- **Date:** 2026-12-05
- **Paper:** *Diophantine sets over global function fields*, `arXiv:2611.31218` (`math.NT`)
- **Contribution:** [#6737 — `contributions/2026-12-05_dprm_global_function_fields/NOTE.md`](../contributions/2026-12-05_dprm_global_function_fields/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7023` | **Lemma ID:** `LEM-2026-12-05-333315886`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `3459fa75bc6b69b143867f4018e43bf7c84dfbdf8498190e53177c226c4b8663`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Executed 697 zero-float exact checks across F_q[t] Frobenius splitting, exact Theta(b) quartic algebraic identities, valuation parity, tame Selmer orthogonality |W_v||W'_v|=4, and line 492 q=3, g=0 threshold behavior.
Audited DPRMff261123-1.tex (705 lines): caught negative threshold q^{s_1}+c_1 = -1 when K=F_3(t), g=0, S_Phi empty, s_1=1 (line 492), undefined A (line 477), duplicate imports, and missing period/bib entries.
Proved 20 constructive zero-axiom Lean 4.36.0 theorems (0 sorry, 0 Classical.choice, 0 Quot.sound) bringing cumulative total to 9,480.
