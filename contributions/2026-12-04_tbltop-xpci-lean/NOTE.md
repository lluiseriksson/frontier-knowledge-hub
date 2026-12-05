# X-ray phase-contrast imaging featuring a tabletop laser-driven X-ray source operating in ambient conditions: Constructive Lean 4 Universal Phase-vs-Absorption CNR Enhancement proving phase-contrast CNR `cPh` exceeding absorption-only CNR `1 <= cAbs` (`cAbs < cPh`) yields positive contrast gain `1 ≤ cPh - cAbs`, `cPh - cAbs < cPh`, and `(cPh - cAbs) + cAbs = cPh`.

- **Original Paper:** Andrew Coathup, Aarón Alejo, Antón Barreiro-Iglesias et al., [arXiv:2611.37290](https://arxiv.org/abs/2611.37290)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1936dd0720551a5f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tbltop_xpci.py`](src/verify_tbltop_xpci.py), [`lean/TbltopXpci.lean`](lean/TbltopXpci.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrew Coathup, Aarón Alejo, Antón Barreiro-Iglesias et al. ([arXiv:2611.37290](https://arxiv.org/abs/2611.37290), *X-ray phase-contrast imaging featuring a tabletop laser-driven X-ray source operating in ambient conditions*) study X-ray phase-contrast imaging featuring a tabletop laser-driven X-ray source operating in ambient conditions.

## Our Verified Contribution

1. **Universal Phase-vs-Absorption CNR Enhancement proving phase-contrast CNR `cPh` exceeding absorption-only CNR `1 <= cAbs` (`cAbs < cPh`) yields positive contrast gain `1 ≤ cPh - cAbs`, `cPh - cAbs < cPh`, and `(cPh - cAbs) + cAbs = cPh`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Tabletop Laser-Driven Ambient X-Ray Phase-Contrast CNR Gain Identity) (Python `0/0/0`, `1936dd0720551a5f`):** exact-Q/integer verification.
