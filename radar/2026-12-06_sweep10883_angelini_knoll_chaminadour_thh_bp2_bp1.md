# Sweep #10883 — Exact Computation of THH_*(BP<2>, BP<1>) & Non-Thom-ness of BP<n> (n >= 2) at p = 2 (`arXiv:2603.11440`, Cycle #886)

- **Date:** 2026-12-06
- **Paper:** *Topological Hochschild homology of truncated Brown--Peterson spectra II*, `arXiv:2603.11440` (`Topological Hochschild Homology, Truncated Brown-Peterson Spectra & Chromatic Bott`)
- **Contribution:** [#10334 — `contributions/2026-12-06_angelini_knoll_chaminadour_thh_bp2_bp1/NOTE.md`](../contributions/2026-12-06_angelini_knoll_chaminadour_thh_bp2_bp1/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10913` | **Lemma ID:** `LEM-2026-12-06-333316245`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_angelini_knoll_chaminadour_thh_bp2_bp1.py`, `-W error`, 30 exact Araki-BP<n> degree/THH(*,F_p)/Brun-Poincare series checks, sha256 `27871d4559a48479ba650b86db5cd4f6840844d342c7bdef0655d215f231d8e0`) + Lean 4.36.0 (`AngeliniKnollChaminadourThhBp2Bp1.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `27871d4559a48479ba650b86db5cd4f6840844d342c7bdef0655d215f231d8e0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact THH_*(BP<2>, BP<1>) splitting (Theorem thm:main): computes all BP<1>_*-module extensions from THH_*(BP<1>) using a Brun spectral sequence.
- General Brun computational tool (Proposition prop:brunss): gives inductive cap-product passage from THH_*(BP<n-1>) to THH_*(BP<n>, BP<n-1>).
- Non-Thom classification completed (Theorem thm:main-thom): proves no E_3-MU form of BP<n> (n >= 2) at p=2 is a Thom spectrum of a 2-fold loop map.
