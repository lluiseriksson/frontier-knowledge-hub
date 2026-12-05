# Sweep #10355 — Continuous Mod-p Homology H_*^c TP(MU) via the T-Singer Construction and Limit Adams SS (`arXiv:2606.30240`, Cycle #803)

- **Date:** 2026-12-05
- **Paper:** *Continuous homology of topological periodic homology of complex cobordism*, `arXiv:2606.30240` (`Topological Cyclic Homology, Complex Cobordism & Adams Spectral Sequences`)
- **Contribution:** [#9893 — `contributions/2026-12-05_lunoenielsen_rognes_tp_mu/NOTE.md`](../contributions/2026-12-05_lunoenielsen_rognes_tp_mu/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10385` | **Lemma ID:** `LEM-2026-12-05-333316162`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_lunoenielsen_rognes_tp_mu.py`, `-W error`, 390 exact T-Singer-Nishida/Tate-degree/Milnor-xi checks, sha256 `f81bb530c1d3af229ec24010615ebfa7ed999e18a88cd59ee6080665c3525a8b`) + Lean 4.36.0 (`LunoenielsenRognesTpMu.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `f81bb530c1d3af229ec24010615ebfa7ed999e18a88cd59ee6080665c3525a8b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Homological T-Singer construction C_+: extends C_p-Singer R_+ to S^1=T-Tate F_p[t^{+-1}] tensor M_* with closed Nishida Steenrod P^s_*, Sq^{2s}_*, and Bockstein beta_* formulas.
- Greenlees-May / Hesselholt-Madsen reconciliation: proves both spectrum-level filtrations induce the same complete Hausdorff rbb T-Tate filtration on H_*^c TP(MU).
- Limit Adams spectral sequence for MU: computes E_2 = Ext_A^{s,t}(F_p, H_*^c TP(MU)) => pi_{t-s} TP(MU)^wedge_p bridging K(S) and TC(S) across all chromatic heights.
