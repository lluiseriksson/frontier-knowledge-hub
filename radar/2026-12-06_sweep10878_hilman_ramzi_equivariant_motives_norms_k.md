# Sweep #10878 — G-Localizing Motives, Multiplicative Norms on Nonconnective K_G & Normed Dennis Trace (`arXiv:2603.15873`, Cycle #881)

- **Date:** 2026-12-06
- **Paper:** *Equivariant localizing motives and multiplicative norms on algebraic K-theory*, `arXiv:2603.15873` (`Equivariant Localizing Motives, Multiplicative Norms & Algebraic K-Theory`)
- **Contribution:** [#10329 — `contributions/2026-12-06_hilman_ramzi_equivariant_motives_norms_k/NOTE.md`](../contributions/2026-12-06_hilman_ramzi_equivariant_motives_norms_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10908` | **Lemma ID:** `LEM-2026-12-06-333316240`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_hilman_ramzi_equivariant_motives_norms_k.py`, `-W error`, 409 exact equivariant-cube alternating-sum/Tambara-norm/S_3-Mackey checks, sha256 `fe1e9bce69289cccba43834f7fd7422bc6ce58dd0a961284ca1317bc40c466ba`) + Lean 4.36.0 (`HilmanRamziEquivariantMotivesNormsK.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `fe1e9bce69289cccba43834f7fd7422bc6ce58dd0a961284ca1317bc40c466ba`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Norm invariance of G-motives (Theorem A, Theorem B): proves N_H^K preserves G-motivic equivalences and endows Mot^loc_G and nonconnective K_G with unique G-multiplicative norm structures.
- Borel tensor powers & splitting motives (Cor. C, Theorem D): deduces ((-)^{otimes X})_{hG} preserves motivic equivalences and upgrades connective K^cn_G to normed splitting motives.
- Normed Dennis trace & realizability (Theorems E, F): builds genuine equivariant THH with G-lax symmetric monoidal Dennis trace K -> THH and proves every G-spectrum is K_G(C).
