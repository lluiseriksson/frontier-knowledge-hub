# Sweep #8818 — Proof Checking Continuous Reachability (dL & Lean 4 ARCH-COMP) (`arXiv:2611.25303`, Cycle #590)

- **Date:** 2026-12-05
- **Paper:** *Proof Checking Continuous Reachability*, `arXiv:2611.25303` (`Hybrid Systems, Differential Dynamic Logic & Verified Reachability`)
- **Contribution:** [#8511 — `contributions/2026-12-05_dl_taylor_reachability_proof_checker/NOTE.md`](../contributions/2026-12-05_dl_taylor_reachability_proof_checker/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8848` | **Lemma ID:** `LEM-2026-12-05-333315949`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 25 exact checks PASS (`PICARD_CONTRACTION_CHECKS=10`, `UNSOUND_WITNESS_CHECKS=8`, `TABLE_INVARIANT_CHECKS=7`); Lean 4.36.0 `DlTaylorReachabilityChecker.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `43521402365db626a031a04249997c55b373c06a2f04eb5eb110931080276b03`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Relative Completeness (`Theorems 3–7`):** Any $\epsilon$-contractive Picard-valid Taylor model trace (including preconditioned compositions) admits a deductive proof in differential dynamic logic ($\mathsf{d}\mathcal{L}$) using only `dI`, `dC`, `Enc`, and `StepExt`.
**Soundness Bug Audits (`Sec. B`, `Table 1`):** Certifies 8/8 Ariadne ARCH-COMP traces (e.g., Robertson 3, 134,888 steps) in Lean 4 while refuting 9/9 Flow* and JuliaReach traces via exact rational finite-time blowup witnesses on $x' = x^2$.
**Exact Symbolic + Rational Verification:** Formalized 20 zero-axiom Lean 4 theorems (Robertson mass conservation, Flow*/JuliaReach cross-multiplied gap witnesses, Picard validity invariance) backed by 25 exact `Fraction` Python checks.
