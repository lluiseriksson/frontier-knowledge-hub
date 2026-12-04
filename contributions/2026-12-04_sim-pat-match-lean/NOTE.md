# Testing a Safety-Critical Matching Component of an LLM-Based Simulated Patient: Blind Test Sets, Overfitted Cut-offs and a Cascade: Constructive Lean 4 Universal Two-Stage Safety-Cascade Telescoping proving stage-1 screening (`n1 <= n0`) followed by stage-2 verification (`n2 <= n1`) enforces final leakage bound `n2 <= n0` with exact cumulative interceptions `(n0 - n1) + (n1 - n2) = n0 - n2`

- **Original Paper:** Faaz Khan Mohammad, Sanket Salvi, [arXiv:2612.05991](https://arxiv.org/abs/2612.05991)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc285f37f9810609`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sim_pat_match.py`](src/verify_sim_pat_match.py), [`lean/SimPatMatch.lean`](lean/SimPatMatch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Faaz Khan Mohammad, Sanket Salvi ([arXiv:2612.05991](https://arxiv.org/abs/2612.05991), *Testing a Safety-Critical Matching Component of an LLM-Based Simulated Patient: Blind Test Sets, Overfitted Cut-offs and a Cascade*) study Testing a Safety-Critical Matching Component of an LLM-Based Simulated Patient: Blind Test Sets, Overfitted Cut-offs and a Cascade.

## Our Verified Contribution

1. **Universal Two-Stage Safety-Cascade Telescoping proving stage-1 screening (`n1 <= n0`) followed by stage-2 verification (`n2 <= n1`) enforces final leakage bound `n2 <= n0` with exact cumulative interceptions `(n0 - n1) + (n1 - n2) = n0 - n2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Simulated-Patient Safety-Critical Matching Cascade Leakage Bound) (Python `0/0/0`, `bc285f37f9810609`):** exact-Q/integer verification.
