# Sweep #10872 — Discrete Coefficient Criterion & Nontrivial Open-Invariant Mayer-Vietoris Sequence for Ample Groupoids (`arXiv:2603.20861`, Cycle #875)

- **Date:** 2026-12-06
- **Paper:** *Discrete Coefficients and Open Invariant Covers in the Homology of Ample Groupoids*, `arXiv:2603.20861` (`Ample Groupoid Homology, Discrete Coefficients & Open Invariant Covers`)
- **Contribution:** [#10323 — `contributions/2026-12-06_melodia_ample_groupoid_discrete_mv/NOTE.md`](../contributions/2026-12-06_melodia_ample_groupoid_discrete_mv/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10902` | **Lemma ID:** `LEM-2026-12-06-333316234`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_melodia_ample_groupoid_discrete_mv.py`, `-W error`, 1498 exact Moore-complex boundary^2=0/clopen-splitting/Mayer-Vietoris checks, sha256 `c15f2d8bd17ab9d68ca6a2831cdcdde54709ed4e8140c43ddff24a4ec42e0e0c`) + Lean 4.36.0 (`MelodiaAmpleGroupoidDiscreteMv.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `c15f2d8bd17ab9d68ca6a2831cdcdde54709ed4e8140c43ddff24a4ec42e0e0c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Discrete coefficient criterion (Theorem thm:A): proves Phi_X is always injective and is an isomorphism iff every compactly supported continuous f: X -> A is locally constant.
- Clopen cover degeneracy (Theorem thm:B): proves two clopen invariant sets covering G^(0) split G into three clopen pieces with d_n = 0.
- Genuine open-invariant Mayer-Vietoris (Theorems thm:C, thm:D): builds long exact sequence for open invariant covers and exhibits connecting iso H_1(G) ~= H_0(G|_{U_1 n U_2}) ~= Z.
