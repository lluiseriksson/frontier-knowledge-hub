# An Adaptive Multi-Agent Framework for Decentralized Bounding-Box Fusion in Object Detection (`arXiv:2612.15425`)

- **Cycle:** `#3418` | **Contrib:** `#26788` | **Sweep:** `#29879`
- **Opportunity ID:** `OPP-2026-12-10-29784`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV); Multiagent Systems (cs.MA)`
- **Python Verifier (`-W error`):** [`verify_decentralized_bbox_fusion_mas.py`](./verify_decentralized_bbox_fusion_mas.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3b74bf643e93ceafe81aec65ed3e0bc7720c0909d89903e07e9fe7ca4e451a02`
- **Lean 4.36.0 Module:** [`DecentralizedBboxFusionMas.lean`](./DecentralizedBboxFusionMas.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact 2D bounding-box IoU symmetry & cluster threshold, decentralized WBF fixed-point equivalence with zero-drift confidence-weighted gossip, and COCO 21-detector Precision/Recall F1 harmonic-mean envelope.

- Verified 3 exact-Q multi-agent detection fusion suites confirming symmetric IoU bounds, zero-drift pairwise WBF gossip invariance, and min(P,R) <= F1 <= (P+R)/2
- Formalized 20 Init-only Lean 4.36.0 theorems including wbf_gossip_conserves_weighted_sum, f1_le_arithmetic_mean, and wbf_convex_upper_bound (ALL_ZERO_BAD)
