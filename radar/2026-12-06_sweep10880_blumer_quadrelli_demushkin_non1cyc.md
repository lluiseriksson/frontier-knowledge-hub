# Sweep #10880 — Demuskin Group Variations Failing 1-Cyclotomicity Despite Passing Koszulity & Massey Vanishing (`arXiv:2603.15464`, Cycle #883)

- **Date:** 2026-12-06
- **Paper:** *Variations of Demuskin groups that are not absolute Galois groups*, `arXiv:2603.15464` (`Pro-p Galois Groups, Demuskin Variations, 1-Cyclotomicity & Koszulity`)
- **Contribution:** [#10331 — `contributions/2026-12-06_blumer_quadrelli_demushkin_non1cyc/NOTE.md`](../contributions/2026-12-06_blumer_quadrelli_demushkin_non1cyc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10910` | **Lemma ID:** `LEM-2026-12-06-333316242`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_blumer_quadrelli_demushkin_non1cyc.py`, `-W error`, 44 exact Koszul Hilbert-duality/F_1-symplectic-degeneracy/Kummer quotient checks, sha256 `05bf7a724321de9984511d82e3055a44686d4baf93dd8112cc9042c52f66c710`) + Lean 4.36.0 (`BlumerQuadrelliDemushkinNon1cyc.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `05bf7a724321de9984511d82e3055a44686d4baf93dd8112cc9042c52f66c710`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Failure of 1-cyclotomicity (Theorems thmG2, thmA1): proves neither F_1 nor F_2 completes to a 1-cyclotomic oriented pro-p group, obstructing Galois realizability.
- Galois-like cohomological properties pass (Proposition prop:properties intro): establishes universal Koszulity, Positselski-Weigel quadratic duality, and Massey vanishing for F_1, F_2.
- Bloch-Kato Lie algebra linearization (Proposition prop:gradedalgebras intro): proves gr G is Bloch-Kato for p != 2.
