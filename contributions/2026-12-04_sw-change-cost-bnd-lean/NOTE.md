# Complexity as Change Cost: A Unified Software Complexity Model and the Solvability Boundary of AI Coding Agents: Constructive Lean 4 Universal change-cost solvability proving whenever local edit cost `cLoc` plus cross-module coupling cost `cCoup` fits inside agent budget `B` (`cLoc + cCoup <= B`), exact headroom conserves `(cLoc + cCoup) + (B - (cLoc + cCoup)) = B`

- **Original Paper:** Yun Wang, [arXiv:2612.00752](https://arxiv.org/abs/2612.00752)
- **Date (UTC):** 2026-12-04T12:05:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4d792ce60938e8b4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sw_change_cost_bnd.py`](src/verify_sw_change_cost_bnd.py), [`lean/SwChangeCostBnd.lean`](lean/SwChangeCostBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yun Wang ([arXiv:2612.00752](https://arxiv.org/abs/2612.00752), *Complexity as Change Cost: A Unified Software Complexity Model and the Solvability Boundary of AI Coding Agents*) study Complexity as Change Cost: A Unified Software Complexity Model and the Solvability Boundary of AI Coding Agents.

## Our Verified Contribution

1. **Universal change-cost solvability proving whenever local edit cost `cLoc` plus cross-module coupling cost `cCoup` fits inside agent budget `B` (`cLoc + cCoup <= B`), exact headroom conserves `(cLoc + cCoup) + (B - (cLoc + cCoup)) = B` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Software Complexity Change-Cost Coding-Agent Solvability Boundary) (Python `0/0/0`, `4d792ce60938e8b4`):** exact-Q/integer verification.
