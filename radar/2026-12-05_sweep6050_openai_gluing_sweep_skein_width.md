# Sweep #6050 — OpenAI Family 381 (P2): Gluing, Sweep Operators & Skein Width (`arXiv:openai-math-381-p2-gluing-sweeps`, Cycle #420)

- **Date:** 2026-12-05
- **Paper:** *Gluing, sweep operators and skein width in dimension four (OpenAI math Family 381)*, `arXiv:openai-math-381-p2-gluing-sweeps` (`math.GT`)
- **Contribution:** [#5874 — `contributions/2026-12-05_openai_gluing_sweep_skein_width/NOTE.md`](../contributions/2026-12-05_openai_gluing_sweep_skein_width/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6075` | **Lemma ID:** `LEM-2026-12-05-333315780`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `8d1d20cb7ebe4fdbfea84f0ad50f252200f0289bfb83ae5ac381d72ee2cf0094`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact integral Bareiss determinants vs reduced cokernel cardinalities |Z^r / A^T Z^r| and rational Gaussian elimination A u = 0 => u = 0.
Proved writhe centering (w/2,-w/2) delta-invariance, crossing/curl balance, ghost (-1,-2)+(2,2) shift, and universal 2x2 Newton + Cayley-Hamilton trace identities over Int and Q.
Formalized Cramér sweep elimination (det A)*u1 = 0 and constructive Nat proof d*d=1 -> d=1 (Theorem eval:seed) across 20 zero-axiom Lean 4.36.0 theorems.
