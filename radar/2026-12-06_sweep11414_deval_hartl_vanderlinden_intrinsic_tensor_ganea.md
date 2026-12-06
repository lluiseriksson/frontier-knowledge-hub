# Sweep #11414 — Intrinsic Cosmash Bilinear Products and Ganea Six-Term Homology in Semi-Abelian Categories (`arXiv:2512.03951`, Cycle #972)

- **Date:** 2026-12-06
- **Paper:** *Intrinsic tensor products and a Ganea-type extension of the five-term exact sequence*, `arXiv:2512.03951` (`Category Theory, Semi-Abelian Homology & Non-Abelian Tensor Products`)
- **Contribution:** [#10752 — `contributions/2026-12-06_deval_hartl_vanderlinden_intrinsic_tensor_ganea/NOTE.md`](../contributions/2026-12-06_deval_hartl_vanderlinden_intrinsic_tensor_ganea/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11444` | **Lemma ID:** `LEM-2026-12-06-333316331`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_deval_hartl_vanderlinden_intrinsic_tensor_ganea.py`, `-W error`, 2818 exact extraspecial p^{1+2}_+ 2-nilpotent commutator bilinearity, cr_3=0 & Ganea checks, sha256 `a3c5ef0bd2960a4ce3181bb7d6be7c74c1b763e0eab648bc542e34c37930fb4c`) + Lean 4.36.0 (`DevalHartlVanDerLindenIntrinsicTensorGanea.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `a3c5ef0bd2960a4ce3181bb7d6be7c74c1b763e0eab648bc542e34c37930fb4c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Cross-Effect & Operadic Cosmash Theorem (Sections 1-3): proves right-exactness of cosmash bilinear products and characterizes bi-cocontinuous bifunctors on abelian varieties via 2-nilpotent symmetric operads.
- Ganea Six-Term Sequence & Internal Action Cores (Sections 4-6): extends the 5-term homology exact sequence via a Ganea term and generalizes tensor products of group/Lie representations to Beck modules.
