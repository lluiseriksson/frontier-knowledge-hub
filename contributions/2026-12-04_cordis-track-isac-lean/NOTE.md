# CORDIS-Track: Tracking-Aware Coordinated Resource Allocation for Distributed Cell-Free ISAC: Constructive Lean 4 Universal ISAC resource-allocation constraint proving joint communication-plus-tracking allocation `rComm + rTrk <= rMax` leaves non-negative coordination headroom and bounds tracking power (`rTrk <= rMax - rComm`)

- **Original Paper:** Mehdi Zafari, Rang Liu, A. Lee Swindlehurst, [arXiv:2612.00601](https://arxiv.org/abs/2612.00601)
- **Date (UTC):** 2026-12-04T07:17:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee4c0c84a2642a17`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cordis_track_isac.py`](src/verify_cordis_track_isac.py), [`lean/CordisTrackIsac.lean`](lean/CordisTrackIsac.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mehdi Zafari, Rang Liu, A. Lee Swindlehurst ([arXiv:2612.00601](https://arxiv.org/abs/2612.00601), *CORDIS-Track: Tracking-Aware Coordinated Resource Allocation for Distributed Cell-Free ISAC*) study CORDIS-Track: Tracking-Aware Coordinated Resource Allocation for Distributed Cell-Free ISAC.

## Our Verified Contribution

1. **Universal ISAC resource-allocation constraint proving joint communication-plus-tracking allocation `rComm + rTrk <= rMax` leaves non-negative coordination headroom and bounds tracking power (`rTrk <= rMax - rComm`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CORDIS-Track Distributed Cell-Free ISAC Joint Resource-Budget Law) (Python `0/0/0`, `ee4c0c84a2642a17`):** exact-Q/integer verification.
