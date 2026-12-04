# Diagnosis-Guided Recovery from Curriculum Stalls in Agentic Robot Reinforcement Learning: Constructive Lean 4 Universal Stall-Recovery Progress Bound proving advancing `sGain >= 1` curriculum stages beyond a stalled plateau `sStall + sGain = sNew <= sGoal` strictly reduces remaining stages to mastery `sGoal - sNew < sGoal - sStall`

- **Original Paper:** Hui Yang, Wei Sun, Licheng Zhong, Gim Hee Lee, [arXiv:2612.05022](https://arxiv.org/abs/2612.05022)
- **Date (UTC):** 2026-12-04T18:59:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c585652e7d642fba`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_curr_stall_rec.py`](src/verify_curr_stall_rec.py), [`lean/CurrStallRec.lean`](lean/CurrStallRec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hui Yang, Wei Sun, Licheng Zhong, Gim Hee Lee ([arXiv:2612.05022](https://arxiv.org/abs/2612.05022), *Diagnosis-Guided Recovery from Curriculum Stalls in Agentic Robot Reinforcement Learning*) study Diagnosis-Guided Recovery from Curriculum Stalls in Agentic Robot Reinforcement Learning.

## Our Verified Contribution

1. **Universal Stall-Recovery Progress Bound proving advancing `sGain >= 1` curriculum stages beyond a stalled plateau `sStall + sGain = sNew <= sGoal` strictly reduces remaining stages to mastery `sGoal - sNew < sGoal - sStall` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Diagnosis-Guided Curriculum-Stall Recovery Monotone Advancement Bound) (Python `0/0/0`, `c585652e7d642fba`):** exact-Q/integer verification.
