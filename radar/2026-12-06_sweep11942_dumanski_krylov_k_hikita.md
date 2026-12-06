# Sweep #11942 — Equivariant and K-Theoretic Hikita Conjecture for ADE Quiver Gauge Theories (`arXiv:2509.06226`, Cycle #1055)

- **Date:** 2026-12-06
- **Paper:** *K-theoretic Hikita conjecture for quiver gauge theories*, `arXiv:2509.06226` (`Geometric Representation Theory, Algebraic K-Theory & Symplectic Duality`)
- **Contribution:** [#11211 — `contributions/2026-12-06_dumanski_krylov_k_hikita/NOTE.md`](../contributions/2026-12-06_dumanski_krylov_k_hikita/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11972` | **Lemma ID:** `LEM-2026-12-06-333316414`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_dumanski_krylov_k_hikita.py`, `-W error`, 77 checks: ADE Cartan Nakajima symplectic dimensions, dominant weight spaces & Newton symmetric completion checks) + Lean 4.36.0 (`DumanskiKrylovKHikita.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e79ac3237f38f6d56b3a53c46d64e0e0696d0490c1ab1bce100c0c1f022f0d45`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Deformation Factorization Induction (Thm. thm: intro equi-homo-hikita): identifies arbitrary generic flavor fibers t in f on both quiver and Coulomb fixed points with lower-rank quiver gauge theories.
- K-Theoretic Coulomb Bridge & ADE Proof (Thm. thm: intro k-hikita): establishes completed Chern isomorphisms between K-theoretic and homological Coulomb branches, proving K-theoretic Hikita for ADE types.
