# Sweep #11429 — Parabolic K-Motivic Hecke Categories and Singular K-Theory Soergel Bimodules (`arXiv:2511.19618`, Cycle #987)

- **Date:** 2026-12-06
- **Paper:** *The Parabolic K-motivic Hecke Category*, `arXiv:2511.19618` (`Geometric Representation Theory, K-Motives & Soergel Bimodules`)
- **Contribution:** [#10767 — `contributions/2026-12-06_eberhardt_eteve_parabolic_k_motivic_hecke/NOTE.md`](../contributions/2026-12-06_eberhardt_eteve_parabolic_k_motivic_hecke/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11459` | **Lemma ID:** `LEM-2026-12-06-333316346`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_eberhardt_eteve_parabolic_k_motivic_hecke.py`, `-W error`, 128 checks) + Lean 4.36.0 (`EberhardtEteveParabolicKMotivicHecke.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `312d9a82d770defd8938649a6cd3416f99392a11996df35421011cc4099151df`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formality & Pure Parity K-Motives (Corollary 1.2): proves pointwise purity of parabolic Bott-Samelson pushforwards, giving H_{P,Q} ~ Ch^b(H_{P,Q}^{pure}).
- Singular K-Theory Soergel Bimodules (Theorem 1.1 & Quantum Satake): identifies pure parabolic K-motives with SBim_{P,Q}, bridging spherical affine Hecke categories to Cautis-Kamnitzer's annular spiders for SL_n.
