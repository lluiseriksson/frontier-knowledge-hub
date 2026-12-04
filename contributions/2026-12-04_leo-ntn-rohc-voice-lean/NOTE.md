# Voice Call Capacity of LEO NR-NTN: Impact of Robust Header Compression and Semi-Persistent Scheduling: Constructive Lean 4 Universal VoIP header-compression savings bound proving compressing IP/UDP/RTP overhead (`hRoHC < hFull`) strictly lowers total transmitted voice-packet size (`P + hRoHC < P + hFull`) by exact saving `hFull - hRoHC`

- **Original Paper:** Ashkan Moharrami, Halim Yanikomeroglu, [arXiv:2612.00312](https://arxiv.org/abs/2612.00312)
- **Date (UTC):** 2026-12-04T07:17:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`174ff75f68eb06dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_leo_ntn_rohc_voice.py`](src/verify_leo_ntn_rohc_voice.py), [`lean/LeoNtnRohcVoice.lean`](lean/LeoNtnRohcVoice.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ashkan Moharrami, Halim Yanikomeroglu ([arXiv:2612.00312](https://arxiv.org/abs/2612.00312), *Voice Call Capacity of LEO NR-NTN: Impact of Robust Header Compression and Semi-Persistent Scheduling*) study Voice Call Capacity of LEO NR-NTN: Impact of Robust Header Compression and Semi-Persistent Scheduling.

## Our Verified Contribution

1. **Universal VoIP header-compression savings bound proving compressing IP/UDP/RTP overhead (`hRoHC < hFull`) strictly lowers total transmitted voice-packet size (`P + hRoHC < P + hFull`) by exact saving `hFull - hRoHC` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LEO NR-NTN VoIP Robust-Header-Compression Packet-Size Reduction) (Python `0/0/0`, `174ff75f68eb06dd`):** exact-Q/integer verification.
