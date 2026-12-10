# PI-SAE: Aligning Sparse Autoencoders with Shape-Part Concepts for 3D Multimodal Foundation Models (`arXiv:2612.08557`)

- **Cycle:** `#3272` | **Contrib:** `#25857` | **Sweep:** `#28843`
- **Opportunity ID:** `OPP-2026-12-10-28748`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_pisae_3d_part_concepts.py`](./verify_pisae_3d_part_concepts.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b84717c3871032fa960ad8516e1fc5e3e3058603352649d24de3d44ccda7ec56`
- **Lean 4.36.0 Module:** [`Pisae3dPartConcepts.lean`](./Pisae3dPartConcepts.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies top-k ReLU sparse autoencoder support <= 2 (eq:encoder), L1-normalized positive/negative concept activation contrast L1(delta) = 1 <= 2 (eq:sample_profile), and concentrated simplex distribution q supported on 2/4 part concepts (eq:pairwise-concentration).

- Verified 3 exact-Q 3D sparse-autoencoder suites confirming top-k activation masking, L1 profile contrast 1 <= 2, and sparse part-concept simplex concentration
- Formalized 20 Init-only Lean 4.36.0 theorems including l1_simplex_diff_upper_two, pairwise_contrast_symmetric, and top_k_sparsity_bound (ALL_ZERO_BAD)
