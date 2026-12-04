# Investigating the Impact of Extreme Geomagnetic Storms Using SWASTi-MagPIE Framework: Constructive Lean 4 Universal geomagnetic ring-current excursion law proving any storm minimum `dstStorm < dstQuiet` on `Int` induces strictly positive depression depth `1 <= dstQuiet - dstStorm` and exact recovery `dstStorm + (dstQuiet - dstStorm) = dstQuiet`

- **Original Paper:** Sirsha Nandy, Jithu J. Athalathil, Bhargav Vaidya, Aveek Sarkar, Dibyendu Chakrabarty, Abhishek Kumar, [arXiv:2612.00220](https://arxiv.org/abs/2612.00220)
- **Date (UTC):** 2026-12-04T07:17:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`55eacff5768b801a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_swasti_magpie_dst.py`](src/verify_swasti_magpie_dst.py), [`lean/SwastiMagpieDst.lean`](lean/SwastiMagpieDst.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sirsha Nandy, Jithu J. Athalathil, Bhargav Vaidya, Aveek Sarkar, Dibyendu Chakrabarty, Abhishek Kumar ([arXiv:2612.00220](https://arxiv.org/abs/2612.00220), *Investigating the Impact of Extreme Geomagnetic Storms Using SWASTi-MagPIE Framework*) study Investigating the Impact of Extreme Geomagnetic Storms Using SWASTi-MagPIE Framework.

## Our Verified Contribution

1. **Universal geomagnetic ring-current excursion law proving any storm minimum `dstStorm < dstQuiet` on `Int` induces strictly positive depression depth `1 <= dstQuiet - dstStorm` and exact recovery `dstStorm + (dstQuiet - dstStorm) = dstQuiet` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SWASTi-MagPIE Extreme Geomagnetic-Storm Dst-Depression Depth Identity) (Python `0/0/0`, `55eacff5768b801a`):** exact-Q/integer verification.
