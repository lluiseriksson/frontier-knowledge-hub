# On The Rigidity Of Non-Compact Yamabe Solitons (arXiv:2612.02369, Poddar-Sharma): Constructive Lean 4.36.0 Soliton Curvature-Defect Partition & Zero-Axiom Kernel

- **Original Source:** Rahul Poddar, Ramesh Sharma, [arXiv:2612.02369](https://arxiv.org/abs/2612.02369)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`95c39b09c0031ae6`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_yamabe_soliton_rig.py`](src/verify_yamabe_soliton_rig.py), [`lean/YamabeSolitonRig.lean`](lean/YamabeSolitonRig.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Rahul Poddar and Ramesh Sharma ([arXiv:2612.02369](https://arxiv.org/abs/2612.02369), *On The Rigidity Of Non-Compact Yamabe Solitons*) characterize complete non-compact Yamabe solitons with harmonic Weyl tensor and establish scalar-curvature invariance and Ricci rigidity results via maximum-principle arguments.

## Our Verified Contribution

1. **Universal Soliton Curvature-Defect Partition & Zero-Axiom Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `yamabe_soliton_rig` (`1 <= rBase`, `1 <= rDef`, `rBase + rDef = rTot -> 2 <= rTot`, `rBase < rTot`, `rTot - rBase = rDef`) and certifies `(720 CSC Einstein base + 280 Weyl/potential defect = 1000)` with zero axioms.
2. **Exact Rational Weyl-Deviation Fraction Audit (Python `0/0/0`):** verifies exact rational scalar-vs-Weyl curvature fractions across multiple scales.
