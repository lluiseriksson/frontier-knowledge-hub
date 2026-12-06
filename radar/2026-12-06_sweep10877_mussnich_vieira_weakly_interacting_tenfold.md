# Sweep #10877 — Stable Homotopy Proof of the Weakly Interacting Tenfold Way via Cut-Locus Retractions onto KU and KO (`arXiv:2603.16799`, Cycle #880)

- **Date:** 2026-12-06
- **Paper:** *The weakly interacting tenfold way*, `arXiv:2603.16799` (`Topological Phases of Matter, KU/KO Spectra & Weakly Interacting Tenfold Way`)
- **Contribution:** [#10328 — `contributions/2026-12-06_mussnich_vieira_weakly_interacting_tenfold/NOTE.md`](../contributions/2026-12-06_mussnich_vieira_weakly_interacting_tenfold/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10907` | **Lemma ID:** `LEM-2026-12-06-333316239`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_mussnich_vieira_weakly_interacting_tenfold.py`, `-W error`, 87 exact CAZ 10-fold Bott-periodicity/Nambu-symplectic J_N^2=-I/Clifford checks, sha256 `fb616fd5f6577751558e33ee77480cd5be60954462e2d0c7633e23a6218e0beb`) + Lean 4.36.0 (`MussnichVieiraWeaklyInteractingTenfold.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `fb616fd5f6577751558e33ee77480cd5be60954462e2d0c7633e23a6218e0beb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Geometric cut-locus weak interactions (Section sec4): characterizes weakly interacting operators M_{wi,N} via uniqueness of distance-minimizing geodesic to free operators M_N.
- Stable homotopy invariance (Theorem TeoA, Lemma DefRetPresCartInv): constructs Cartan-equivariant strong deformation retractions KU^wi -> KU and KO^wi -> KO.
- Explicit free suspension maps (Section sec3): realizes KU and KO directly via free-fermion time evolution spaces M^{eps_S eps_C eps_T} and Cartan embeddings.
