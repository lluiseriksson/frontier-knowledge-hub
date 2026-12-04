# Evaluating Code Slop in Long-Horizon Coding Agents: Constructive Lean 4 Universal codebase-bloat conservation proving positive redundant code slop (`1 <= locSlop`) inside total generated code (`locClean + locSlop = locTot`) inflates total LOC strictly above essential clean code (`locClean < locTot`)

- **Original Paper:** Shubham Gandhi, Shyam Agarwal, Nachiket Kotalwar, Atharva Naik, [arXiv:2612.01914](https://arxiv.org/abs/2612.01914)
- **Date (UTC):** 2026-12-04T09:44:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`968cd8841ad68028`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_code_slop_longh.py`](src/verify_code_slop_longh.py), [`lean/CodeSlopLongh.lean`](lean/CodeSlopLongh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shubham Gandhi, Shyam Agarwal, Nachiket Kotalwar, Atharva Naik ([arXiv:2612.01914](https://arxiv.org/abs/2612.01914), *Evaluating Code Slop in Long-Horizon Coding Agents*) study Evaluating Code Slop in Long-Horizon Coding Agents.

## Our Verified Contribution

1. **Universal codebase-bloat conservation proving positive redundant code slop (`1 <= locSlop`) inside total generated code (`locClean + locSlop = locTot`) inflates total LOC strictly above essential clean code (`locClean < locTot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Long-Horizon Coding-Agent Clean-vs-Slop LOC Overhead Partition) (Python `0/0/0`, `968cd8841ad68028`):** exact-Q/integer verification.
