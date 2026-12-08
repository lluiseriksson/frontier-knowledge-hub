# Sweep #18785 — Unconditional Short-Advice Diffie-Hellman to Discrete Log Reduction via Genus-2 Jacobians (`arXiv:2611.22290`, Cycle #1668)

- **Date:** 2026-12-08
- **Paper:** *A Little Advice Suffices: Diffie-Hellman Is as Hard as Discrete Logarithm*, `arXiv:2611.22290` (`Cryptographic Reductions, Analytic Number Theory & Genus-2 Jacobians (math.NT, cs.CR)`)
- **Contribution:** [#17518 — `contributions/2026-12-08_diffie_hellman_smooth_advice/NOTE.md`](../contributions/2026-12-08_diffie_hellman_smooth_advice/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18815` | **Lemma ID:** `LEM-2026-12-08-333317027`
- **Verification:** **CLEAN PASS** — python -W error verify_diffie_hellman_smooth_advice.py -> CHECKS=182/182, OVERALL: ALL PASS; lean -DwarningAsError=true DiffieHellmanSmoothAdvice.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `3ba1e29d1e03f1971213d604a5f4e338a5784f4abc476c07caa98a69f9bbb18f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q check of Theorem thm:smooth smoothness exponent threshold K*(theta, delta) = (13+30*delta)/(delta*(30*theta-17)), yielding K*(3/4, 1/8) = 268/11 < 25
Exact F_p and F_{p^2} point counting on genus-2 hyperelliptic curves y^2 = f(x) checking Weil bounds and L(1) = #J_f(F_p) inside Lenstra-Pila-Pomerance intervals
Exact simulation of Lemma lem:ph implicit Pohlig-Hellman in non-cyclic Sylow q-subgroups & 3-step CRT decoding recovering discrete logs alongside 20 Lean 4.36.0 theorems
