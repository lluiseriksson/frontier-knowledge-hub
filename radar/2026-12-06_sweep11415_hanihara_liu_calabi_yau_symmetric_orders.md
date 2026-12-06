# Sweep #11415 — Left and Right Calabi-Yau DG Structures on Derived and Singularity Categories of Symmetric Orders (`arXiv:2512.03836`, Cycle #973)

- **Date:** 2026-12-06
- **Paper:** *Calabi-Yau structures on derived and singularity categories of symmetric orders*, `arXiv:2512.03836` (`Representation Theory, Calabi-Yau DG Categories & Cluster Algebras`)
- **Contribution:** [#10753 — `contributions/2026-12-06_hanihara_liu_calabi_yau_symmetric_orders/NOTE.md`](../contributions/2026-12-06_hanihara_liu_calabi_yau_symmetric_orders/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11445` | **Lemma ID:** `LEM-2026-12-06-333316332`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_hanihara_liu_calabi_yau_symmetric_orders.py`, `-W error`, 246 exact Frobenius Gram symmetry/invertibility, Q[S_3] Hochschild b^2=0 & CY dimension shift checks, sha256 `2347a2a91d78491a73110f89df768821048e4aa5e0b4eb30c9d633ff74cc5fff`) + Lean 4.36.0 (`HaniharaLiuCalabiYauSymmetricOrders.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `2347a2a91d78491a73110f89df768821048e4aa5e0b4eb30c9d633ff74cc5fff`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- DG Enhancement of Amiot's Criterion (Theorem A): proves the connecting morphism delta : H^0(D HH(B, M_B)) -> H^1(D HH(C, M^C)) preserves non-degeneracy under dg local-cover hypotheses.
- Calabi-Yau & Cluster Realizations (Theorems B, D & Corollary C): establishes genuine right (d-1)-CY on sg_dg(Lambda), left d-CY on D^b_dg(mod Lambda), and triangle equivalences sg(Lambda) ~ C_Pi.
