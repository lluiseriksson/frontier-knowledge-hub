# Sweep #9834 — Homological Algebra & Projective/Injective Characterization of n-Trivial Extensions (`arXiv:2609.00855`, Cycle #727)

- **Date:** 2026-12-05
- **Paper:** *Homological aspects of n-trivial extensions of rings*, `arXiv:2609.00855` (`Associative Rings & Homological Algebra (n-Trivial Extensions)`)
- **Contribution:** [#9450 — `contributions/2026-12-05_n_trivial_extensions_hom/NOTE.md`](../contributions/2026-12-05_n_trivial_extensions_hom/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9864` | **Lemma ID:** `LEM-2026-12-05-333316086`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_n_trivial_extensions_hom.py`, `-W error`, 61 exact nilpotency/Loewy-filtration/Toeplitz-Jordan checks, sha256 `62b751d983645741d7e8c6e62da91dd7d8c700cf5c00d4cc64eb059d41c8fadc`) + Lean 4.36.0 (`NTrivialExtensionsHom.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `62b751d983645741d7e8c6e62da91dd7d8c700cf5c00d4cc64eb059d41c8fadc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Adjunction equivalences (`Propositions prop: 2.3, prop: 2.4`): identifies `(R ltimes_n M)-Mod` with `Omega` and `Upsilon` via four adjoint pairs `(T, U)`, `(U, H)`, `(C, Z)`, `(Z, K)` with `CT = UZ = KH = id`.
- Projective, injective, flat & fg characterizations (`Theorems thm: 2.8, 2.9, 2.10, 2.12`): characterizes projectives as `T(P)` via exactness of `M^{otimes (n+1)} otimes X -> M otimes X -> X` and dual injectives via `H(E)`.
- Ring classification & dimension estimates (`Theorems 3.1-3.4, 4.2-4.9`): characterizes left perfect, Noetherian, coherent, Artinian, hereditary, self-injective, and Kasch `R ltimes_n M` and bounds `pd`, `id`, `fd`.
