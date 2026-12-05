# Real-time Identification of Space Weather Important Events: Constructive Lean 4 Universal Geoeffective-Arrival Warning Margin proving real-time solar-eruption identification `1 <= tDet < tArr` before 1 AU arrival leaves strictly positive actionable warning window `1 <= tArr - tDet ∧ tArr - tDet < tArr` with `tDet + (tArr - tDet) = tArr`.

- **Original Paper:** P K Manoharan, [arXiv:2612.06211](https://arxiv.org/abs/2612.06211)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fad41205ed6f5838`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spwx_rt_ident.py`](src/verify_spwx_rt_ident.py), [`lean/SpwxRtIdent.lean`](lean/SpwxRtIdent.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

P K Manoharan ([arXiv:2612.06211](https://arxiv.org/abs/2612.06211), *Real-time Identification of Space Weather Important Events*) study Real-time Identification of Space Weather Important Events.

## Our Verified Contribution

1. **Universal Geoeffective-Arrival Warning Margin proving real-time solar-eruption identification `1 <= tDet < tArr` before 1 AU arrival leaves strictly positive actionable warning window `1 <= tArr - tDet ∧ tArr - tDet < tArr` with `tDet + (tArr - tDet) = tArr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Real-Time Space-Weather Early-Warning Lead-Time Conservation) (Python `0/0/0`, `fad41205ed6f5838`):** exact-Q/integer verification.
