# Sweep #5620 — CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows: Constructive Lean 4 Universal Bilateral CAD Tolerance Equivalence proving for nominal dimension `nom`, tolerance `tol >= 0`, and part measurement `x` in `Int`, bilateral containment `nom - tol <= x ∧ x <= nom + tol` holds if and only if absolute deviation obeys `Int.natAbs (x - nom) <= Int.toNat tol` (`arXiv:2612.06015`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Jiale Liu, Guanguan Ke, Shaokun Zhang, Xinchen Zhang, Huazheng Wang, Qingyun Wu ([arXiv:2612.06015](https://arxiv.org/abs/2612.06015))
- **Contribution:** `contributions/2026-12-04_cadagent-bench-lean` (#5456)
- **Verification:** Python `0/0/0` (`4201537c924674b7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Bilateral CAD Tolerance Equivalence proving for nominal dimension `nom`, tolerance `tol >= 0`, and part measurement `x` in `Int`, bilateral containment `nom - tol <= x ∧ x <= nom + tol` holds if and only if absolute deviation obeys `Int.natAbs (x - nom) <= Int.toNat tol` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CADAgentBench Mechanical Bilateral Tolerance-Band Equivalence) (`0/0/0`):** exact arithmetic audit (`4201537c924674b7`).
