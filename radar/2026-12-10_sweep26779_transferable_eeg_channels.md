# Sweep #26779 — Learning Transferable Channels for Exact-Budget Domain Generalization in Cross-Subject EEG Emotion Recognition (`arXiv:2612.09349`, Cycle #2988)

- **Date:** 2026-12-10
- **Paper:** *Learning Transferable Channels for Exact-Budget Domain Generalization in Cross-Subject EEG Emotion Recognition*, `arXiv:2612.09349` (`Human-Computer Interaction & Machine Learning (cs.HC; cs.AI; cs.LG)`)
- **Contribution:** [#24133 — `contributions/2026-12-10_transferable_eeg_channels/NOTE.md`](../contributions/2026-12-10_transferable_eeg_channels/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26684` | **Verifier SHA-256:** `8ab214fd00e6ab1db15c24165f14eda3de8d7bf6699d88f1207c77537ed0e75a`
- **Verification:** **CLEAN PASS** — `python -W error verify_transferable_eeg.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TransferableEEGChannels.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q/combinatorial suites covering Frank-Wolfe simplex feasibility/duality gap, TopK straight-through identity, and Jaccard bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including fw_simplex_sum_preserved, fw_gap_nonneg, and ste_forward_identity (ALL_ZERO_BAD)
