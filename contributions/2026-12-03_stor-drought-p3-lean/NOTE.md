# Resource Adequacy with Renewables and Storage -- Part III: Long Renewable Droughts and a Two-Part Capacity Credit for Storage: Constructive Lean 4 Universal two-part credit conservation proving decomposing total storage capacity credit `cTot = cPow + cDur` into instantaneous power and multi-day drought duration recovers each component identically (`cTot - cPow = cDur /\ cTot - cDur = cPow`)

- **Original Paper:** Philip Q. Hanser, [arXiv:2612.01840](https://arxiv.org/abs/2612.01840)
- **Date (UTC):** 2026-12-04T07:17:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2b6a824c9c650671`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stor_drought_p3.py`](src/verify_stor_drought_p3.py), [`lean/StorDroughtP3.lean`](lean/StorDroughtP3.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Philip Q. Hanser ([arXiv:2612.01840](https://arxiv.org/abs/2612.01840), *Resource Adequacy with Renewables and Storage -- Part III: Long Renewable Droughts and a Two-Part Capacity Credit for Storage*) study Resource Adequacy with Renewables and Storage -- Part III: Long Renewable Droughts and a Two-Part Capacity Credit for Storage.

## Our Verified Contribution

1. **Universal two-part credit conservation proving decomposing total storage capacity credit `cTot = cPow + cDur` into instantaneous power and multi-day drought duration recovers each component identically (`cTot - cPow = cDur /\ cTot - cDur = cPow`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Resource Adequacy Part III Two-Part Power-and-Duration Storage Credit Conservation) (Python `0/0/0`, `2b6a824c9c650671`):** exact-Q/integer verification.
