# Sweep #18738 — Depth-Free Canonical Homography Invariance, Plucker Klein Quadric & Cross-Rig Perception (`arXiv:2612.09726`, Cycle #1621)

- **Date:** 2026-12-08
- **Paper:** *LORD: Canonical Virtual Cameras and Plucker Ray Scene Tokenization for Cross-Rig Driving*, `arXiv:2612.09726` (`Autonomous Driving, Multi-View Geometry & Scene Representation (cs.CV, cs.RO)`)
- **Contribution:** [#17471 — `contributions/2026-12-08_lord_canonical_camera_tokenizer/NOTE.md`](../contributions/2026-12-08_lord_canonical_camera_tokenizer/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18768` | **Lemma ID:** `LEM-2026-12-08-333316980`
- **Verification:** **CLEAN PASS** — python -W error verify_lord_canonical_camera_tokenizer.py -> CHECKS=30/30, OVERALL: ALL PASS; lean -DwarningAsError=true LordCanonicalCameraTokenizer.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `7e785598f2c75e3ac232329b55ed01544751f2c6ab87d6406874198d5f3b29ea`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q^3x3 projective homography verification H = K_c*dR*K_n^{-1} over rational SO(3) rotations proving heterogeneous camera focal/principal-point variations collapse identically onto canonical virtual views
Constructive Klein quadric orthogonality proof <t x d, d> = 0 and <t x d, t> = 0 for ego-frame Plucker rays plus Euclidean pose-augmentation invariance and permutation-invariant view pooling
Exact cross-rig benchmark audit across nuScenes/KITTI-360 (33.3 vs 27.4 OOD BEV IoU), 14-rig PCCR 3D detection (20.4 vs 18.5 OOD mAP), and AlpaSim closed-loop (+5.8/+9.0 driving gain)
