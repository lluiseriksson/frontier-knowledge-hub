# Sweep #10844 — C_2-Equivariant Immersions P(n*rho) -> 2^{phi(2n-1)}*rho & Equivariant James Periodicity via KR-Theory (`arXiv:2604.25260`, Cycle #847)

- **Date:** 2026-12-06
- **Paper:** *Immersions of C_2-projective spaces via KR-theory*, `arXiv:2604.25260` (`Equivariant Algebraic Topology, Atiyah Real K-Theory & C_2-Projective Immersions`)
- **Contribution:** [#10295 — `contributions/2026-12-06_gmwy_kr_immersion_c2_projective/NOTE.md`](../contributions/2026-12-06_gmwy_kr_immersion_c2_projective/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10874` | **Lemma ID:** `LEM-2026-12-06-333316206`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_gmwy_kr_immersion_c2_projective.py`, `-W error`, 287 exact James-function/Bott-periodicity/R(C_2) checks, sha256 `4c1fe79218dfb2d5b3651ed74cb507441fbf2c9f93b45a52bb934610c5ec07c7`) + Lean 4.36.0 (`GmwyKrImmersionC2Projective.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `4c1fe79218dfb2d5b3651ed74cb507441fbf2c9f93b45a52bb934610c5ec07c7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Equivariant immersion theorem (Theorem main:immersions): establishes C_2-equivariant immersions P(n*rho) -> 2^{phi(2n-1)}*rho via KR-theory.
- Equivariant James periodicity (Theorem thm:C2JamesPeriodicity): proves stable suspension equivalences of C_2-stunted projective spaces shifted by 2^{phi(2n-1)}*rho.
- Cancellation & localized slice SS: combines Meier-Shi-Zeng localized slice computations with a C_2-equivariant bundle cancellation theorem.
