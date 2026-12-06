# Sweep #10835 — Weight-Complete Categories = Additive Categories via K(A) & Steenrod Right Completion of Sp (`arXiv:2605.00783`, Cycle #838)

- **Date:** 2026-12-05
- **Paper:** *Unbounded Weight Structures: (Re)construction and Completion*, `arXiv:2605.00783` (`Unbounded Weight Structures, Complete Weight Categories & Spectral Steenrod Modules`)
- **Contribution:** [#10286 — `contributions/2026-12-05_nikolaus_putzstuck_weight_structures/NOTE.md`](../contributions/2026-12-05_nikolaus_putzstuck_weight_structures/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10865` | **Lemma ID:** `LEM-2026-12-05-333316197`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_nikolaus_putzstuck_weight_structures.py`, `-W error`, 428 exact orthogonality/filtration/connectivity checks, sha256 `316ccadc398860f3f7c716c9f3ccb2187a805aa90a7adf0f52346f9089d32584`) + Lean 4.36.0 (`NikolausPutzstuckWeightStructures.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `316ccadc398860f3f7c716c9f3ccb2187a805aa90a7adf0f52346f9089d32584`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Universal weight completion (Theorem Theorem_intro, Corollary cor:intro-kw): establishes an equivalence K(-): Cat^{add,idem} ~= {complete weight categories} via Ch(A).
- Kappa-compact generation (Theorem introthm:gen-weight): constructs weight structures from arbitrary small sets S of kappa-compact objects via S[-n]^perp.
- Spectral Steenrod right completion (Proposition prop_intro_standard): identifies the right weight completion of Sp as LMod(hom_Sp(Z,Z)), explaining spectral recovery from Adams homology.
