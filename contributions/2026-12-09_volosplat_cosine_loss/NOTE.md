# VoLoDSplat: Voxel-based Hierarchical Feed-forward Gaussian Splatting (`arXiv:2612.10951`)

- **Cycle:** `#2348` | **Contrib:** `#20084` | **Sweep:** `#22135`
- **Opportunity ID:** `OPP-2026-12-09-22165`
- **Domain:** `Voxel-based Feed-forward 3D Gaussian Splatting (cs.CV, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_volosplat_cosine_loss.py`](./verify_volosplat_cosine_loss.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=91dd1e56dbbd87b356edb1459e78d4b46d44d45e1bfda31e3dd1ef7301abbfe2`
- **Lean 4.36.0 Module:** [`lean/VoloSplatCosineLoss.lean`](./lean/VoloSplatCosineLoss.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies VoLoDSplat RGB L2+LPIPS loss monotonicity and exact Lagrange/Cauchy-Schwarz feature cosine alignment enclosure in [-1, 1].

- Verified 3 exact-Q VoLoDSplat loss-decomposition and Cauchy-Schwarz cosine-similarity bounds confirming |cos| <= 1
- Formalized 20 Init-only Lean 4.36.0 theorems including feat_lagrange_id, feat_cauchy_schwarz, and feat_unit_dot_ge_neg_one (ALL_ZERO_BAD)
