# Combinatorial proofs and refinements of three triple sums of Wei, Yu and Ruan (arXiv:2612.07805)

- **Authors:** Haijun Li, Michael J. Schlosser (`math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_li_schlosser_wei_yu_ruan_triple_sums.py](verify_li_schlosser_wei_yu_ruan_triple_sums.py) — `16/16` exact $\mathbb{Q}[[q]]$ formal power-series checks pass (`CERT_SHA256=3bff73770da256003c4dd8c6a981799c7b08d98f03efc17eebe1e7a62606e171`).
  - Verifies exact coefficient-by-coefficient equality over $\mathbb{Q}[[q]]$ (`Fraction`, zero floats) for all three Wei–Yu–Ruan triple sums: positive identity `eq:main` up to $q^{14}$ across $5$ rational $(a,b)$ specializations, signed even identity `eq:wyr-even` up to $q^{12}$ across $4$ $(x,y)$ specializations, and signed odd identity `eq:wyr-odd` (cleared of $(y - xyq)$) up to $q^{12}$ across the same $4$ specializations, plus Example 1 staircase merge invariants.
- **Lean 4.36.0 kernel:** [LiSchlosserWeiYuRuanTripleSums.lean](lean/LiSchlosserWeiYuRuanTripleSums.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
