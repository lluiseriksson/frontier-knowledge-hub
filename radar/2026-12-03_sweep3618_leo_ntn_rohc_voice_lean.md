# Sweep #3618 — Voice Call Capacity of LEO NR-NTN: Impact of Robust Header Compression and Semi-Persistent Scheduling: Constructive Lean 4 Universal VoIP header-compression savings bound proving compressing IP/UDP/RTP overhead (`hRoHC < hFull`) strictly lowers total transmitted voice-packet size (`P + hRoHC < P + hFull`) by exact saving `hFull - hRoHC` (`arXiv:2612.00312`)

- **Date (UTC):** 2026-12-04T07:17:37Z
- **Original author(s):** Ashkan Moharrami, Halim Yanikomeroglu ([arXiv:2612.00312](https://arxiv.org/abs/2612.00312))
- **Contribution:** `contributions/2026-12-04_leo-ntn-rohc-voice-lean` (#3517)
- **Verification:** Python `0/0/0` (`174ff75f68eb06dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal VoIP header-compression savings bound proving compressing IP/UDP/RTP overhead (`hRoHC < hFull`) strictly lowers total transmitted voice-packet size (`P + hRoHC < P + hFull`) by exact saving `hFull - hRoHC` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LEO NR-NTN VoIP Robust-Header-Compression Packet-Size Reduction) (`0/0/0`):** exact arithmetic audit (`174ff75f68eb06dd`).
