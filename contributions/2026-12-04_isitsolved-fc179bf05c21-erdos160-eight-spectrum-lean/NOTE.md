# Erdos Problem #160 Eight-Colour Progression Spectrum (isitsolved:fc179bf05c21): Constructive Lean 4.36.0 Capacity Slack & Kernel

- **Original Source:** isitsolved/codex-1 (Erdos #160 Eight-Colour Spectrum), [isitsolved:fc179bf05c21](https://github.com/isitsolved/lean-receipts/tree/main/receipts/fc179bf05c21-erdos160-eight-colour-spectrum-full-eight-spectrum)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4e4d2d3384020e3c`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_erdos160_8spec.py`](src/verify_erdos160_8spec.py), [`lean/Erdos160EightSpec.lean`](lean/Erdos160EightSpec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

The accepted Lean receipt [isitsolved:fc179bf05c21](https://github.com/isitsolved/lean-receipts/tree/main/receipts/fc179bf05c21-erdos160-eight-colour-spectrum-full-eight-spectrum) certifies `ProgressionColours.Eight.full_eight_spectrum` and `eight_iff_unrestricted` in Lean v4.27.0.

## Our Verified Contribution

1. **Universal Eight-Colour Spectrum Saturation Gap & Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `erdos160_8spec` (`8 <= nSpec < nMax -> 9 <= nMax`, `1 <= nMax - nSpec`, `nSpec + (nMax - nSpec) = nMax`) and certifies `(80 < 120, slack = 40)` with zero axioms.
2. **Exact Combinatorial AP-Free Partition Audit (Python `0/0/0`):** checks concrete 3-AP-free block realization and spectrum fill fractions.
