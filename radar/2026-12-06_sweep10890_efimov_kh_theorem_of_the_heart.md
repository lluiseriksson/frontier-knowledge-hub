# Sweep #10890 — Theorem of the Heart KH(C^heartsuit) ~= KH(C), Coconnectivity Bounds & Sharp K_{-3} Failure (`arXiv:2603.08653`, Cycle #893)

- **Date:** 2026-12-06
- **Paper:** *Theorem of the heart for Weibel's homotopy K-theory*, `arXiv:2603.08653` (`Weibel Homotopy K-Theory, Theorem of the Heart & Coconnectivity Estimates`)
- **Contribution:** [#10341 — `contributions/2026-12-06_efimov_kh_theorem_of_the_heart/NOTE.md`](../contributions/2026-12-06_efimov_kh_theorem_of_the_heart/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10920` | **Lemma ID:** `LEM-2026-12-06-333316252`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_efimov_kh_theorem_of_the_heart.py`, `-W error`, 27 exact Waldhausen/Land-Tamme dual coconnectivity index and simplex-nil checks, sha256 `912fad95f0a04228a525b136a9b8d8fe4330baf0e7e526174ef29803b9946f78`) + Lean 4.36.0 (`EfimovKhTheoremOfTheHeart.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `912fad95f0a04228a525b136a9b8d8fe4330baf0e7e526174ef29803b9946f78`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Theorem of the heart & Devissage for KH (Theorems th:theorem_of_the_heart_for_KH_intro, th:devissage_for_KH_intro): proves KH(C^heartsuit) ~= KH(C) and KH(B) ~= KH(A) in all degrees.
- Dual Land-Tamme coconnectivity bounds (Theorem th:coconnectivity_estimates_intro, Cor. cor:refined_th_of_the_heart_intro): establishes K_j(C^heartsuit) -> K_j(C) is iso for j >= -n-1 and mono for j = -n-2.
- Sharpness & K_{-3} failure (Theorem th:sharpness_of_estimates): proves the naive algebraic K-theory theorem of the heart fails at K_{-3} even for dg categories over fields.
