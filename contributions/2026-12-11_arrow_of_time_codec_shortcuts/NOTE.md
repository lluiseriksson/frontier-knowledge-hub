# Video and World Models Should Understand the Arrow of Time, but Can Secretly Cheat with Compression Artifacts Instead (`arXiv:2612.17284`)

- **Cycle:** `#3499` | **Contrib:** `#27254` | **Sweep:** `#30405`
- **Opportunity ID:** `OPP-2026-12-11-30310`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV); Artificial Intelligence (cs.AI); Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_arrow_of_time_codec_shortcuts.py`](./verify_arrow_of_time_codec_shortcuts.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7b740411131423dc0f5e55a68ebcff62e4e2acce213249c06ba179a57ec81301`
- **Lean 4.36.0 Module:** [`ArrowOfTimeCodecShortcuts.lean`](./ArrowOfTimeCodecShortcuts.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies asymmetric H.264/23 first-half video quality bias above 50% chance (PSNR 74.0% +/- 2.5%, SSIM 74.5% +/- 2.5%, Bytes 92.0% vs Raw 47.0%) and COCOCHAOS / AoT Codec-Free shortcut decomposition separating true temporal semantics from codec cues.

- Verified 3 exact-Q Arrow-of-Time suites confirming H.264/23 half-video asymmetry above 50% chance and COCOCHAOS / AoT-CF shortcut decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including additive_shortcut_inflation, codec_shortcut_gap_equal_diff, and h264_psnr_lower_exceeds_chance (ALL_ZERO_BAD)
