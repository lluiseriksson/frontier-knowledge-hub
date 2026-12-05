# Sweep #7891 — Normal Forms and Complete Relations for Circuits in Agda (`arXiv:2611.40581`, Cycle #549)

- **Date:** 2026-12-05
- **Paper:** *Normal Forms and Complete Relations for Circuits in Agda*, `arXiv:2611.40581` (`Equational Circuit Completeness / Constructive Algebra / Agda`)
- **Contribution:** [#7623 — `contributions/2026-12-05_agda_circuit_normal_forms/NOTE.md`](../contributions/2026-12-05_agda_circuit_normal_forms/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7921` | **Lemma ID:** `LEM-2026-12-05-333315909`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float cert PASS (`TOTAL_CHECKS=382`) + Lean 4.36.0 (`20` thms, `0 sorry`, `0` bad axioms) (SHA-256 `9536e978392968932f9ae06133747fff25170036bbb3474620bd01c36e31c342`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
20 zero-axiom constructive Lean 4.36.0 theorems formalizing generic by-normalization completeness, mixed-radix subgroup tower products, Coxeter involution/far-commutation/braid laws, verified S_3 ract equations, wreath |Z_N wr S_n|, and Pauli |p^(2n)|
Verified 382 pure-stdlib exact combinatorial checks validating exhaustive ract coset-table equations and factorial mixed-radix bijections for symmetric groups S_1 through S_5
Recorded setoid-over-quotient trade-off enabling computable sections and refl-discharged obligations across 61 verified safe Agda modules
