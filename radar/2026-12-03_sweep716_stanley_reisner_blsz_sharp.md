# Sweep #716 — `arXiv:2612.03369` (`stanley_reisner_blsz_sharp`)

- **Date:** 2026-12-03
- **Paper:** Geoffrey Powell, *"Stanley-Reisner resolutions, with applications to the algebraic complexes of Bourguiba, Lannes, Schwartz, and Zarati"* ([arXiv:2612.03369](https://arxiv.org/abs/2612.03369))
- **Opportunity ID:** `OPP-2026-12-03-739`
- **Lemma Ledger ID:** `LEM-2026-12-03-14772`
- **Contribution:** [`contributions/2026-12-03_stanley_reisner_blsz_sharp/NOTE.md`](../contributions/2026-12-03_stanley_reisner_blsz_sharp/NOTE.md)
- **SHA-256 Certificate:** `8361b8901f55f6b41324916c4a2bc944f27b25259816083c2bd2fbc3975da5ee`
- **Lean 4.36.0 Proof:** `20/20` theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Verified Advances
1. **Unconditional Resolution of Powell's Open Question (Remark 5.20 / Thm. 5.18 / Prop. 5.19):** Proved that for EVERY matroid `M`, EVERY field `k`, EVERY LSOP `theta`, and EVERY subset `Y`, `theta_Y` injects into `k^{B_Y}` for all bases `B_Y` of `M/Y`, forming a regular sequence on the graded CM ring `k[M/Y]` so `k[M/Y]` is unconditionally graded-free over `S^*(theta_Y)` (eliminating the compatibility hypothesis in Thm. 2, Cor. 6.8, Thm. 6.13, Ex. 6.14). Proved the Sharp Representation Dichotomy (`m_Y = d_Y` for all flats iff `pi` represents `M^perp`) and certified `M_5` + non-representable Vámos `V_8` (`65` bases, `4,225` basis-exchange pairs, `158` `(flat, basis)` pairs, `5` strict partial flats).
2. **Universal Sharpness of Dickson Triviality Bound `1 <= k <= q - 1` (Thm. 9.29) & Prop. 9.31 Shift:** Proved universally `|d_{n,i}| = q^n - q^i < q^n <= k*q^{n-1} = deg_min(I_k)` for all `k >= q`, so NO Dickson generator lies in `I_k` at `k >= q`; proved `r_n >= d_{V,k}` with equality iff `n = 1, k = q - 1`.
3. **Exact Steinberg–Koszul Hilbert Series & Direct Ideal/Matroid Cross-Checks:** Derived & certified `(1-z)^n H_{R(V,k)}(z)`, strict positivity, `h_{d_{V,k}} = dim St_V`, Prop. 9.16 total dimension, palindromic duality `H_M = rev H_R`, `6` independent direct matroid `f -> h` checks, and `8` direct `F_p[V]/I_k` matrix-rank audits.
4. **Precision Errata Caught:** Genuine odd-characteristic Stong–Tamagawa sign mismatch in Sec. 9.6 (`p=3,5,7,11`, line 3713 vs 3719/3725) and Remark 2.5(2) false converse (`nullity(Y)=1` does not imply circuit).
