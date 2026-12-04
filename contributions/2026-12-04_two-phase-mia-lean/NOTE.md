# Enhanced Two-Phase Membership Inference Attacks on Large Language Models: Constructive Lean 4 Universal Two-Phase Candidate Pruning Conservation proving phase-1 filtering (`n1 <= n0`) followed by phase-2 verification (`n2 <= n1`) satisfies exact rejected-sample telescoping `(n0 - n1) + (n1 - n2) = n0 - n2`

- **Original Paper:** Ahmad Mohammadi, Ivan Habernal, [arXiv:2612.05728](https://arxiv.org/abs/2612.05728)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b74235443d28ff2d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_two_phase_mia.py`](src/verify_two_phase_mia.py), [`lean/TwoPhaseMia.lean`](lean/TwoPhaseMia.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ahmad Mohammadi, Ivan Habernal ([arXiv:2612.05728](https://arxiv.org/abs/2612.05728), *Enhanced Two-Phase Membership Inference Attacks on Large Language Models*) study Enhanced Two-Phase Membership Inference Attacks on Large Language Models.

## Our Verified Contribution

1. **Universal Two-Phase Candidate Pruning Conservation proving phase-1 filtering (`n1 <= n0`) followed by phase-2 verification (`n2 <= n1`) satisfies exact rejected-sample telescoping `(n0 - n1) + (n1 - n2) = n0 - n2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Enhanced Two-Phase LLM Membership-Inference Funnel Conservation) (Python `0/0/0`, `b74235443d28ff2d`):** exact-Q/integer verification.
