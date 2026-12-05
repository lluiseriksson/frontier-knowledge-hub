# Sweep #6053 — OpenAI Family 381 (P5): Exact Yamabe Invariant -8*sqrt(2)*pi (`arXiv:openai-math-381-p5-exact-yamabe`, Cycle #423)

- **Date:** 2026-12-05
- **Paper:** *The exact Yamabe invariant of an exotic four-sphere (OpenAI math Family 381)*, `arXiv:openai-math-381-p5-exact-yamabe` (`math.DG`)
- **Contribution:** [#5877 — `contributions/2026-12-05_openai_exact_yamabe_4sphere/NOTE.md`](../contributions/2026-12-05_openai_exact_yamabe_4sphere/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6078` | **Lemma ID:** `LEM-2026-12-05-333315783`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `e417a0b9fbf235ce1ba6d5468ac9d9957e5f69ba9095679e350f1712324a39ad`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified canonical coroot calibration h=3, zero orbit gap h/2+|M|^2/2-|v|^2=0, Hermite cancellation, and exact SO(r) moment positivity threshold 1 <= r <= 3.
Exhaustively verified all 6 order-3 cone lifts (1/6, 1/2) x (0, +-1/3) and all 8 spinor weights lambda in {+-x, +-3x, +-x+-y} against Eq. eq:cone-allowed at beta=1/3.
Proved 3*dEq + 1 != 0 modulo 3, crossed-bar seam winding balance, and strict non-attainment margin in 20 zero-axiom Lean 4.36.0 theorems.
