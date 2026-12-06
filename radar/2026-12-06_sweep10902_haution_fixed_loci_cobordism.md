# Sweep #10902 — Landweber Ideal J(G) = I_p(r) & Sharp Fixed-Locus Dimension Filtration Delta^d(G) = F^d_q L + I_p(r) (`arXiv:2602.17451`, Cycle #905)

- **Date:** 2026-12-06
- **Paper:** *Dimension of fixed loci of diagonalizable groups via algebraic cobordism*, `arXiv:2602.17451` (`Equivariant Algebraic Cobordism, Landweber Ideals & Fixed Loci of p-Groups`)
- **Contribution:** [#10353 — `contributions/2026-12-06_haution_fixed_loci_cobordism/NOTE.md`](../contributions/2026-12-06_haution_fixed_loci_cobordism/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10932` | **Lemma ID:** `LEM-2026-12-06-333316264`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_haution_fixed_loci_cobordism.py`, `-W error`, 984 exact Landweber exclusion degree and integer partition Chern-bound checks, sha256 `14da24b5ebb8ff5ad1287aa1c4bb849329d062868de895eae3c298b95f839a6a`) + Lean 4.36.0 (`HautionFixedLociCobordism.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `14da24b5ebb8ff5ad1287aa1c4bb849329d062868de895eae3c298b95f839a6a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Landweber fixed-point-free ideal (Theorem th:no_fixed): proves J(G) = I_p(r) inside the Lazard ring L for every finite abelian p-group of rank r, interpolating between arithmetic genus (r=1) and Chern parity.
- Sharp fixed-locus dimension filtration (Theorem th:main, Cor. cor:Chern_numbers): proves Delta^d(G) = F^d_q L + I_p(r) and establishes the algebraic Kosniowski-Stong partition lower bound.
