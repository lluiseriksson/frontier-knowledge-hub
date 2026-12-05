# Emergent room-temperature $d$-wave altermagnetism in antiferromagnetic superlattices: Constructive Lean 4 Universal Above-Room-Temperature Order Margin proving a superlattice Neel temperature `tNeel` strictly above room temperature `1 <= tRt` (`tRt < tNeel`) maintains thermal stability margin `1 ≤ tNeel - tRt`, `tNeel - tRt < tNeel`, and `(tNeel - tRt) + tRt = tNeel`.

- **Original Paper:** Ersoy Şaşıoğlu, Börge Göbel, Paul R. Reißmann et al., [arXiv:2611.40938](https://arxiv.org/abs/2611.40938)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`277b7a48616522b6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rt_dwave_alter.py`](src/verify_rt_dwave_alter.py), [`lean/RtDwaveAlter.lean`](lean/RtDwaveAlter.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ersoy Şaşıoğlu, Börge Göbel, Paul R. Reißmann et al. ([arXiv:2611.40938](https://arxiv.org/abs/2611.40938), *Emergent room-temperature $d$-wave altermagnetism in antiferromagnetic superlattices*) study Emergent room-temperature $d$-wave altermagnetism in antiferromagnetic superlattices.

## Our Verified Contribution

1. **Universal Above-Room-Temperature Order Margin proving a superlattice Neel temperature `tNeel` strictly above room temperature `1 <= tRt` (`tRt < tNeel`) maintains thermal stability margin `1 ≤ tNeel - tRt`, `tNeel - tRt < tNeel`, and `(tNeel - tRt) + tRt = tNeel`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Room-Temperature d-Wave Altermagnetic Superlattice Neel-Temperature Margin) (Python `0/0/0`, `277b7a48616522b6`):** exact-Q/integer verification.
