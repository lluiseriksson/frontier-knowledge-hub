# Sweep #11428 — Differential KO-Characters via Reduced Eta Invariants and Z/2-Valued Atiyah-Singer Indices (`arXiv:2511.19904`, Cycle #986)

- **Date:** 2026-12-06
- **Paper:** *Index invariants and Eta invariants determine Differential KO theory in degrees that are multiples of 8*, `arXiv:2511.19904` (`Differential K-Theory, KO-Theory & Spin Index Invariants`)
- **Contribution:** [#10766 — `contributions/2026-12-06_su_differential_ko_character_eta/NOTE.md`](../contributions/2026-12-06_su_differential_ko_character_eta/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11458` | **Lemma ID:** `LEM-2026-12-06-333316345`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_su_differential_ko_character_eta.py`, `-W error`, 69 checks) + Lean 4.36.0 (`SuDifferentialKoCharacterEta.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `3308a13b61eee22f608799645a70abf8cc04a653015b8d34d9d0509797563449`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Differential KO-Character Completeness (Sections 4-6): establishes KO-hat(X) ~ KOCH-hat(X) via hexagon isomorphism in degree 0 mod 8.
- Adiabatic Limit Family Index Equivalence (Section 7): proves commutativity of analytic Freed-Lott and enriched-cycle pushforwards for 8k-dimensional Spin submersions is equivalent to Bismut-Cheeger.
