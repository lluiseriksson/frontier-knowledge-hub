# Sweep #6074 — Second-Order Classical Capacity of Entanglement-Breaking Channels (`arXiv:2612.05246`, Cycle #444)

- **Date:** 2026-12-05
- **Paper:** *Second-order classical capacity of entanglement-breaking quantum channels*, `arXiv:2612.05246` (`quant-ph`)
- **Contribution:** [#5898 — `contributions/2026-12-05_eb_second_order_capacity/NOTE.md`](../contributions/2026-12-05_eb_second_order_capacity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6099` | **Lemma ID:** `LEM-2026-12-05-333315804`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `475255546cfb37daf57eb4ca5ca0943ea01f26a060f0434402c520037911b680`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Certified Song & Fang's C^8 -> C^4 measurement EB channel N* over exact Q[log2^-1]: S(w)=7/4*log2, C=1/4*log2, V=11/16*(log2)^2, and slope sum_k b_k*(log w_k)^2 = 2*(log2)^2.
Proved all 6 linear and cubic calibrations identically (31 Fisher sum, 0 linear orthogonality, 0 mixed/skewness cubic sums), POVM sum_k E_k = I_2, and exact multivariate Taylor jet S(q_delta(x)) - S(w) = (31/8)*delta^2*x^4 up to O(x^5, delta^4).
Formalized all 20 EB channel parameter, calibration, commutator bound (144), and positive n^(1/3) trade-off theorems in zero-axiom Lean 4.36.0.
