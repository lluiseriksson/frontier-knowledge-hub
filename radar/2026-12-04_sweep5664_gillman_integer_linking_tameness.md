# Sweep #5664 — Resolution of Gillman's 1969 Integer Linking Conjecture (`arXiv:2612.05983`, Cycle #410)

- **Date:** 2026-12-04
- **Paper:** *Integer linking numbers and tameness of curves in R^3*, `arXiv:2612.05983` (`math.GT`)
- **Contribution:** [#5500 — `contributions/2026-12-04_gillman_integer_linking_tameness/NOTE.md`](../contributions/2026-12-04_gillman_integer_linking_tameness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5689` | **Lemma ID:** `LEM-2026-12-04-333315770`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `78539f6d74e53eb1149e5fb9ba8590b66ebc113cc8e8ffdd32e05da6941392e4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified zero Thurston-norm rigidity (chi_-(Sigma_g) = 0 iff g <= 1) and Euler conservation across innermost-disk compressions and k-circle annular cuts of T^2.
Proved algebraic cancellation of same-side P_0-P_0 annuli under lambda([p_j])=1 and Mayer-Vietoris pigeonhole existence of an essential crossing annulus for all nonzero linking integers n.
Formalized Remark rem:degree parity obstruction (2d != +/-1 in Int) and cyclic m>=3 meridian subdivision gluing in 20 pure Lean 4.36.0 theorems (0 Classical.choice).
