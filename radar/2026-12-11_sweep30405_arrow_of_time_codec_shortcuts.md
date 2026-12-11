# Sweep #30405 — Video and World Models Should Understand the Arrow of Time, but Can Secretly Cheat with Compression Artifacts Instead (`arXiv:2612.17284`, Cycle #3499)

- **Date:** 2026-12-11
- **Paper:** *Video and World Models Should Understand the Arrow of Time, but Can Secretly Cheat with Compression Artifacts Instead*, `arXiv:2612.17284` (`Computer Vision and Pattern Recognition (cs.CV); Artificial Intelligence (cs.AI); Machine Learning (cs.LG)`)
- **Contribution:** [#27254 — `contributions/2026-12-11_arrow_of_time_codec_shortcuts/NOTE.md`](../contributions/2026-12-11_arrow_of_time_codec_shortcuts/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30310` | **Verifier SHA-256:** `7b740411131423dc0f5e55a68ebcff62e4e2acce213249c06ba179a57ec81301`
- **Verification:** **CLEAN PASS** — `python -W error verify_arrow_of_time_codec_shortcuts.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ArrowOfTimeCodecShortcuts.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Arrow-of-Time suites confirming H.264/23 half-video asymmetry above 50% chance and COCOCHAOS / AoT-CF shortcut decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including additive_shortcut_inflation, codec_shortcut_gap_equal_diff, and h264_psnr_lower_exceeds_chance (ALL_ZERO_BAD)
