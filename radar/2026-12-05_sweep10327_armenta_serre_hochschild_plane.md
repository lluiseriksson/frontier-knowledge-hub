# Sweep #10327 — The Serre-Hochschild Plane T^{p,m}(A), Serre Reflection & Han's Conjecture (`arXiv:2609.20220`, Cycle #775)

- **Date:** 2026-12-05
- **Paper:** *The Serre--Hochschild plane of a finite-dimensional algebra*, `arXiv:2609.20220` (`Homological Algebra, Derived Categories & Hochschild Calculus`)
- **Contribution:** [#9865 — `contributions/2026-12-05_armenta_serre_hochschild_plane/NOTE.md`](../contributions/2026-12-05_armenta_serre_hochschild_plane/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10357` | **Lemma ID:** `LEM-2026-12-05-333316134`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_armenta_serre_hochschild_plane.py`, `-W error`, 802 exact Serre-reflection/Gorenstein-SS/Hodge-polyvector checks, sha256 `11e00077d151165e8586f5abfde51ebaca281f6a05c5af8967cb5903331dcc85`) + Lean 4.36.0 (`ArmentaSerreHochschildPlane.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `11e00077d151165e8586f5abfde51ebaca281f6a05c5af8967cb5903331dcc85`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Universal derived plane (`thm:ladder, thm:derinv`): unifies HH^*, dual HH_*, tau-Hochschild shadows, and CY completions without inverting omega.
- Han column self-duality (`thm:reflsmooth, thm:refltate`): Serre reflection pairs columns m and 2-m around the self-dual axis m=1.
- Growth trichotomy under (Fg) (`thm:fg, thm:geom`): proves Han's conjecture for symmetric periodic algebras in any char and exhibits a stably traceless counterexample candidate.
