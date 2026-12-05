# Sweep #9846 — Twisted & Shifted Witt Groups of Smooth Real Curves and Surfaces (`arXiv:2608.18599`, Cycle #739)

- **Date:** 2026-12-05
- **Paper:** *Witt groups of smooth real curves and surfaces*, `arXiv:2608.18599` (`Hermitian K-Theory, Real Algebraic Geometry & Witt Groups`)
- **Contribution:** [#9462 — `contributions/2026-12-05_witt_real_curves_surfaces/NOTE.md`](../contributions/2026-12-05_witt_real_curves_surfaces/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9876` | **Lemma ID:** `LEM-2026-12-05-333316098`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_witt_real_curves_surfaces.py`, `-W error`, 228 exact Balmer-mod4/curve-W0/twisted-Sq2/Gersten-Witt checks, sha256 `1abd20aa5c6fd801f3f249303aaca587f6e64814d70a3e3b914f87ccd8115497`) + Lean 4.36.0 (`WittRealCurvesSurfaces.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `1abd20aa5c6fd801f3f249303aaca587f6e64814d70a3e3b914f87ccd8115497`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Top twisted Witt group (`Corollary cor:small_d_w_d`): generalizes Barge-Ojanguren to arbitrary line-bundle twists and dimensions d <= 3.
- Twisted curve theorem (`Theorem theo:twisted_W_0_curve`): extends Knebusch-Monnier split exact signature sequence and determines empty-real-locus non-square W(X, L) ~= (Z/2)^{g+1}.
- Twisted surface & Steenrod square (`Corollary cor:W1_surface`): reduces W^1(X, L) to H^1(X, I^2_L) and the kernel of Sq_L^2(x) = x^2 + x c_1(L).
