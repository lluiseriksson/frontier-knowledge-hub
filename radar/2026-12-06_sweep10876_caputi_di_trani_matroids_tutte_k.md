# Sweep #10876 — Homotopy Splitting of Matroid K-Theory K(Mat^tc) ~= V_{m,n} Sigma_+^infty B(S_m) ^ Sigma_+^infty B(S_n) (`arXiv:2603.18288`, Cycle #879)

- **Date:** 2026-12-06
- **Paper:** *On the K-theory of matroids with Tutte coverings*, `arXiv:2603.18288` (`Combinatorial K-Theory, Matroids with Tutte Coverings & C_2-Spectra`)
- **Contribution:** [#10327 — `contributions/2026-12-06_caputi_di_trani_matroids_tutte_k/NOTE.md`](../contributions/2026-12-06_caputi_di_trani_matroids_tutte_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10906` | **Lemma ID:** `LEM-2026-12-06-333316238`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_caputi_di_trani_matroids_tutte_k.py`, `-W error`, 243 exact deletion-contraction Tutte-tree/uniform-basis/C_2-duality/S_m-orbit checks, sha256 `998352a5b8ad279aa1dacd92efad79394accbdee7db888195e843c15f6e8fa71`) + Lean 4.36.0 (`CaputiDiTraniMatroidsTutteK.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `998352a5b8ad279aa1dacd92efad79394accbdee7db888195e843c15f6e8fa71`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Homotopy splitting via Devissage (Theorem thmintro, Prop. cor:refinements): identifies K(Mat^tc) with V_{m,n} Sigma_+^infty B(S_m) ^ Sigma_+^infty B(S_n).
- Looped forest reduction: every matroid admits a Tutte covering by direct sums of m loops and n coloops.
- C_2-spectrum duality & graphic restriction (Corollary cor:dual, Theorem thm:iso): lifts the equivalence to genuine C_2-spectra swapping (m, n) and restricts to graphic matroids.
