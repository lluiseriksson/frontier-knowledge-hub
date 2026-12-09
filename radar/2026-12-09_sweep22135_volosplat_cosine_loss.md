# Sweep #22135 — VoLoDSplat: Voxel-based Hierarchical Feed-forward Gaussian Splatting (`arXiv:2612.10951`, Cycle #2348)

- **Date:** 2026-12-09
- **Paper:** *VoLoDSplat: Voxel-based Hierarchical Feed-forward Gaussian Splatting*, `arXiv:2612.10951` (`Voxel-based Feed-forward 3D Gaussian Splatting (cs.CV, cs.AI)`)
- **Contribution:** [#20084 — `contributions/2026-12-09_volosplat_cosine_loss/NOTE.md`](../contributions/2026-12-09_volosplat_cosine_loss/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22165` | **Verifier SHA-256:** `91dd1e56dbbd87b356edb1459e78d4b46d44d45e1bfda31e3dd1ef7301abbfe2`
- **Verification:** **CLEAN PASS** — `python -W error verify_volosplat_cosine_loss.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VoloSplatCosineLoss.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q VoLoDSplat loss-decomposition and Cauchy-Schwarz cosine-similarity bounds confirming |cos| <= 1
- Formalized 20 Init-only Lean 4.36.0 theorems including feat_lagrange_id, feat_cauchy_schwarz, and feat_unit_dot_ge_neg_one (ALL_ZERO_BAD)
