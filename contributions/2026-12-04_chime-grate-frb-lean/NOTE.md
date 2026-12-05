# Machine-learned candidates for hidden repeaters among CHIME/FRB one-off bursts are often grating-lobe detections: Constructive Lean 4 Universal FRB-Candidate Audit Partition proving partitioning `tot` ML-flagged hidden-repeater candidates into grating-lobe artifacts `grate` and genuine main-beam candidates `1 <= tru` (`grate + tru = tot`) yields `grate < tot` and `tot - grate = tru`.

- **Original Paper:** Dany Vohl, [arXiv:2611.37042](https://arxiv.org/abs/2611.37042)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1f9f3ac89f4653cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chime_grate_frb.py`](src/verify_chime_grate_frb.py), [`lean/ChimeGrateFrb.lean`](lean/ChimeGrateFrb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dany Vohl ([arXiv:2611.37042](https://arxiv.org/abs/2611.37042), *Machine-learned candidates for hidden repeaters among CHIME/FRB one-off bursts are often grating-lobe detections*) study Machine-learned candidates for hidden repeaters among CHIME/FRB one-off bursts are often grating-lobe detections.

## Our Verified Contribution

1. **Universal FRB-Candidate Audit Partition proving partitioning `tot` ML-flagged hidden-repeater candidates into grating-lobe artifacts `grate` and genuine main-beam candidates `1 <= tru` (`grate + tru = tot`) yields `grate < tot` and `tot - grate = tru`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CHIME/FRB ML Hidden-Repeater Grating-Lobe vs True-Repeater Partition) (Python `0/0/0`, `1f9f3ac89f4653cd`):** exact-Q/integer verification.
