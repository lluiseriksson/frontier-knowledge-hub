# Sweep #10342 — Recognizing CGW Categories via Classifying Diagrams and Pointed Stable Double Segal Spaces (`arXiv:2607.12327`, Cycle #790)

- **Date:** 2026-12-05
- **Paper:** *Recognizing CGW categories among pointed stable double Segal spaces*, `arXiv:2607.12327` (`Algebraic K-Theory, Double Categories & Higher Segal Spaces`)
- **Contribution:** [#9880 — `contributions/2026-12-05_cgw_pointed_double_segal/NOTE.md`](../contributions/2026-12-05_cgw_pointed_double_segal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10372` | **Lemma ID:** `LEM-2026-12-05-333316149`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_cgw_pointed_double_segal.py`, `-W error`, 235 exact CGW-FinSet/Sdot/Rezk-grid checks, sha256 `45d1179df7b768ef9de030ea668d2d6161f7452112c7b522fa085c1fe197678b`) + Lean 4.36.0 (`CgwPointedDoubleSegal.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `45d1179df7b768ef9de030ea668d2d6161f7452112c7b522fa085c1fe197678b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Reverse CGW double nerve: dualizes vertical morphisms to build a pointed stable double Segal space feeding the S_dot-construction directly to 2-Segal spaces.
- Rezk classifying diagram N^square D: generalizes complete Segal spaces to double categories with shared isomorphisms.
- Recognition equivalence: gives necessary and sufficient homotopical conditions characterizing CGW categories inside pointed stable double Segal spaces.
