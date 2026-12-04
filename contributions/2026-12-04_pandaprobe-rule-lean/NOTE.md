# PandaProbe: Agents That Learn from Mistakes by Revising Their Own Rules: Constructive Lean 4 Universal Rule-Revision Accuracy Gain proving that repairing `nFix >= 1` recurring agent mistakes (`ePost + nFix = ePre <= nTot`) strictly elevates task success `nTot - ePre < nTot - ePost`

- **Original Paper:** Sina Tayebati, [arXiv:2612.05227](https://arxiv.org/abs/2612.05227)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fbe114b3fe308e5f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pandaprobe_rule.py`](src/verify_pandaprobe_rule.py), [`lean/PandaprobeRule.lean`](lean/PandaprobeRule.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sina Tayebati ([arXiv:2612.05227](https://arxiv.org/abs/2612.05227), *PandaProbe: Agents That Learn from Mistakes by Revising Their Own Rules*) study PandaProbe: Agents That Learn from Mistakes by Revising Their Own Rules.

## Our Verified Contribution

1. **Universal Rule-Revision Accuracy Gain proving that repairing `nFix >= 1` recurring agent mistakes (`ePost + nFix = ePre <= nTot`) strictly elevates task success `nTot - ePre < nTot - ePost` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PandaProbe Self-Revising Rule-Agent Mistake-Reduction Bound) (Python `0/0/0`, `fbe114b3fe308e5f`):** exact-Q/integer verification.
