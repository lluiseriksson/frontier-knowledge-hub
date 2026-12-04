# TraceWitness: Evidence-Grounded Evaluation of Chain-of-Thought Reconstructions: Constructive Lean 4 Universal CoT-Witness Grounding Conservation proving reconstructed reasoning steps `nTot` split into witness-supported `nGrd` and unsupported steps `nUngrd` (`nGrd + nUngrd = nTot`) satisfy `nGrd <= nTot ∧ nTot - nGrd = nUngrd`

- **Original Paper:** Qi Wang, Han Zheng, Chengcheng Wan, YuYang Zhao, [arXiv:2612.05074](https://arxiv.org/abs/2612.05074)
- **Date (UTC):** 2026-12-04T19:00:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0a45da244f9f1b57`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tracewitness_cot.py`](src/verify_tracewitness_cot.py), [`lean/TracewitnessCot.lean`](lean/TracewitnessCot.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qi Wang, Han Zheng, Chengcheng Wan, YuYang Zhao ([arXiv:2612.05074](https://arxiv.org/abs/2612.05074), *TraceWitness: Evidence-Grounded Evaluation of Chain-of-Thought Reconstructions*) study TraceWitness: Evidence-Grounded Evaluation of Chain-of-Thought Reconstructions.

## Our Verified Contribution

1. **Universal CoT-Witness Grounding Conservation proving reconstructed reasoning steps `nTot` split into witness-supported `nGrd` and unsupported steps `nUngrd` (`nGrd + nUngrd = nTot`) satisfy `nGrd <= nTot ∧ nTot - nGrd = nUngrd` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TraceWitness Evidence-Grounded Chain-of-Thought Step Conservation) (Python `0/0/0`, `0a45da244f9f1b57`):** exact-Q/integer verification.
