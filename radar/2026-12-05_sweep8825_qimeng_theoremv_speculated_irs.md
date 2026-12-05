# Sweep #8825 — QiMeng-TheoremV: Speculated IRs for Large-Scale RTL Lean Verification (`arXiv:2611.36857`, Cycle #597)

- **Date:** 2026-12-05
- **Paper:** *QiMeng-TheoremV: Agentic Theorem Proving with Speculated IRs for Large-Scale RTL Formal Verification*, `arXiv:2611.36857` (`Agentic Lean 4 Verification, Speculated IRs & RTL Formal Verification`)
- **Contribution:** [#8518 — `contributions/2026-12-05_qimeng_theoremv_speculated_irs/NOTE.md`](../contributions/2026-12-05_qimeng_theoremv_speculated_irs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8855` | **Lemma ID:** `LEM-2026-12-05-333315956`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 8,398 exact checks PASS (`SRT_RECURRENCE_CHECKS=8100`, `CARRY_SAVE_CHECKS=288`, `BUG_AND_TABLE_CHECKS=10`); Lean 4.36.0 `QimengTheoremvSpeculatedIrs.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `8989ab6c8ff29e2a41c1c23673fc781a346bf5f3fa9adaa49e805a008c818f44`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Executable Speculated IR Chains (`Section 2.1–2.3`):** Progressive chains $\mathrm{DUV}\equiv\mathrm{IR}_1\equiv\dots\equiv\mathrm{REF}$ across state, temporal, and declarative (`IR_754`) axes enable fast randomized differential pre-filtering before Lean proof synthesis plus per-output dependency splitting without flattening.
**Hardware Bug & Verification Gains (`Section 4`):** Closes $26,795$ theorems across Fudian FP units (`fadd`, `fmul`, `fdiv`, `fma`), NVDLA `CMAC` ($15,521$ thms), and `PicoRV32` ($2,609$ thms), cutting `fdiv` runtime by $47.6\%$ ($1234\text{m}\to 646\text{m}$) and exposing an unmasked `PicoRV32` `FENCE(rd=1)` register-clearing bug.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 8,398 zero-float Python checks covering radix-4 SRT quotient-remainder preservation, $2^8$ modular carry-save invariance, `PicoRV32` vs Sail counterexample trace, and benchmark scaling bounds.
