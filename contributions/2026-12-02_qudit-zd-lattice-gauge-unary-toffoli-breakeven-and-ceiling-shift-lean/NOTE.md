# Qudit (2+1)D Z_d Lattice Gauge Theory Simulation: Unary-Iteration Toffoli Proof, Break-Even Equivalence & Analytical < 1/L Ceiling-Shift Bound in Lean 4

- **Original Paper:** Samuel Godwood, Doğa Murat Kürkçüoğlu, Gabriel N. Perdue & Alessandro Roggero, [arXiv:2612.02264](https://arxiv.org/abs/2612.02264)
- **Date (UTC):** 2026-12-02T22:32:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bf4593ecd53ab380`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_qudit_lgt_resources.py`](src/verify_qudit_lgt_resources.py), [`lean/QuditLGTResources.lean`](lean/QuditLGTResources.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Samuel Godwood, Doğa Murat Kürkçüoğlu, Gabriel N. Perdue, and Alessandro Roggero ([arXiv:2612.02264](https://arxiv.org/abs/2612.02264), *Resource-efficient quantum simulation of (2+1)-dimensional Z_d lattice gauge theory using qudits*) derive Equation `eq:unary-internal-nodes` (`1 + 2 + ... + 2^{b-1} = 2^b - 1 = N_sq - 1` qudit Toffolis) and Appendix `app:prefactor` (`eq:prefactor-break-even`: continuous break-even rotation-synthesis slope `a_*^{evo}`, noting empirically that restoring the integer ceiling shifts the crossing by `< 0.05`).

## Our Verified Contribution

1. **Constructive Proof of `eq:unary-internal-nodes` & `eq:prefactor-break-even` (Lean 4):** Proves `unaryToffSum b + 1 = 2^b` for ALL `b : Nat` and exact cleared-denominator equivalence between qudit-vs-qubit Toffoli dominance and `a < a_*^{evo}`.
2. **Analytical Proof of the `< 0.05` Integer-Ceiling Shift Remark (Lean 4):** Proves that restoring the integer ceiling `ceil(C_R) = C_R + delta` (`0 <= delta < 1`) shifts the break-even slope downward by AT MOST `1 / L = 1 / log_2(R / eps)`, so whenever `L >= 20` (satisfied throughout Table `tab:prime-results`), `0 <= a_cont - a_ceil < 1/L <= 1/20 = 0.05` holds unconditionally — turning an empirical observation into an exact theorem!
3. **40-Regime Exact `Fraction` Break-Even & `Z_d` Encoding Audit (Python `0/0/0`):** Audits `b = 1..20`, `40` resource regimes (`L in [20, 36]`, `max shift = 1/2000 < 1/20`), and exact `Z_d` group/encoding overheads for primes `d in {3, 5, 7, 11}`.
