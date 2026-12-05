# Sweep #8835 — Graphical Stability Conditions for Sparse Matrix Spaces: Two-Sided Gap (`arXiv:2611.36120`, Cycle #607)

- **Date:** 2026-12-05
- **Paper:** *Graphical stability conditions for sparse matrix spaces: a two-sided gap*, `arXiv:2611.36120` (`Linear Control Theory, Sparse Matrix Spaces & Routh-Hurwitz Combinatorics`)
- **Contribution:** [#8528 — `contributions/2026-12-05_sms_graphical_stability_gap/NOTE.md`](../contributions/2026-12-05_sms_graphical_stability_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8865` | **Lemma ID:** `LEM-2026-12-05-333315966`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 150 exact rational checks PASS (`ORDER3_STABLE_NOT_PEELABLE`, `ORDER4_PACKABLE_NOT_RH`, `ORDER5_RH_OBSTRUCTION`, `STRUCTURAL_POSITIONS_CHECKS`); Lean 4.36.0 `SmsGraphicalStabilityGap.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `5cef4e81e37502f46aceaad5d74a59f8ffcb0b0cca963da59386d0bf03471032`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Five-Tier Structural Stability Hierarchy (`prop:notnec`, `prop:packable-not-rh`, `prop:rh-not-sufficient`):** Proves strict inclusions $\text{peelable} \subsetneq \text{stable} \subsetneq \text{SCC-Routh--Hurwitz} \subsetneq \text{SCC-packable} \subsetneq \text{SCC-rooted\&packable}$ via exact $n=3,4,5$ digraph witnesses.
**Order-4 & Order-5 Routh-Hurwitz Algebraic Obstructions:** Exact Faddeev-LeVerrier charpolys confirm a 4-vertex SCC with $p_3 = p_1 p_2$ forcing $R_{2,0} \equiv 0$, and a 5-vertex SCC with nonvanishing Routh column $(1, 2, -1/2, 5, 3/5, 1)$ yet forced $R_{2,0} = -v/c < 0$ for every sign-preserving realization.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 150 zero-float rational checks covering the structural position count $\lfloor (n+2)^2/4 \rfloor$, $n=5$ hierarchy counts ($20,445,031 < 21,787,581 < 21,793,941 < 33,554,432$), and exact Routh-Hurwitz witnesses.
