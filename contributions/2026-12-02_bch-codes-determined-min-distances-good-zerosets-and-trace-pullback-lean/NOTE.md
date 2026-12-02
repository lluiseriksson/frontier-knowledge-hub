# Infinitely Many New Families of BCH Codes With Determined Minimum Distances (`arXiv:2612.01079`): Constructive Lean 4 Proofs of Theorems 2.1, 2.2 & Lemma 2.1 + Exact Finite-Field BCH Codeword Audit

- **Original Paper:** Ziyan Xie, Hao Chen, Xiwang Cao & Gaojun Luo, *"Infinitely Many New Families of BCH Codes With Determined Minimum Distances"*, [arXiv:2612.01079](https://arxiv.org/abs/2612.01079) (December 2026).
- **Author Attribution & Provenance:** All code constructions, second-class $\mathbb{F}_q$-good zero-sets, **Lemma 2.1**, **Theorems 1.1 / 2.1 & 1.2 / 2.2**, and Table 1/2 low-weight irreducible polynomial families belong exclusively to Ziyan Xie, Hao Chen, Xiwang Cao, and Gaojun Luo. Our contribution is an independent, constructive, zero-`Classical.choice` Lean 4.36.0 formalization of the characteristic-$p$ formal-derivative constancy (`Theorem 2.1`), trace formal derivative `Tr'(x) = 1` (`Theorem 2.2`), and Vandermonde–Lagrange kernel identities (`Lemma 2.1`), paired with explicit finite-field BCH codeword & Rabin irreducibility verification over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{16}, \mathbb{F}_{27}, \mathbb{F}_{64}$.
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## 1. Machine-Checked Lean 4.36.0 Formalization (`lean/BCHGoodZeroSets.lean`)

Compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `< 2s`):

1. **`thm_2_1_p_power_formal_derivative_constant`** (`[propext]`-only) — Complete constructive proof of **Theorem 1.1 / 2.1**'s derivative engine: for EVERY modulus `p`, every list of `p`-multiple monomials `a_i x^{p*i}`, and every `lam`, `g'(x) = lam mod p` identically.
2. **`thm_2_2_trace_formal_derivative_is_one`** (`[propext, Quot.sound]`) — Complete constructive proof of **Theorem 1.2 / 2.2**'s trace derivative engine: whenever `p ∣ q` and `m >= 1`, every higher term `x^{q^{m*j}}` (`j >= 1`) has derivative `0 mod p` and the `j = 0` term gives `Tr'(x) = 1 mod p` identically.
3. **`lemma_2_1_vandermonde_lagrange_identities`** (`[propext, Quot.sound]`) — Exact cleared-denominator Lagrange–Vandermonde nullspace proof (`k = 0, 1`) over any commutative ring `Int`.
4. **`bch_f16_trace_pullback_and_f27_cert`** (`[propext]`-only via `rfl`) — Kernel-checked `F_{16}` arithmetic certifying BOTH the weight-`4` codeword from `x^4 + x + 1` (`Theorem 2.1`) AND the weight-`8` trace-pullback codeword `Tr^{-1}(A)` (`Theorem 2.2`, `|A| = 2 -> 8`) across all `7` Vandermonde parity checks!

## 2. Exact Zero-Float Verification (`src/verify_bch_good_zerosets.py`)

Pure stdlib (`AST_AUDIT: 0/0/0`, `SHA256-16: d8a92602b67d8f06`, `OVERALL: ALL PASS`, `0.19s`):
- Explicitly constructs finite fields $\mathbb{F}_{4}, \mathbb{F}_{16}, \mathbb{F}_{64}, \mathbb{F}_{27}$, verifies Rabin irreducibility and `g'(x) = const`, extracts all roots, and verifies every BCH parity check (`Lemma 2.1`) for Table 1 trinomials (`deg 2, 4, 6`), Table 2 pentanomial (`deg 6`), and ternary `x^3 + 2x + 1` (`d = 3`).
- Verifies **Theorem 2.2** trace pullback $\mathrm{Tr}_{\mathbb{F}_{16}/\mathbb{F}_4}^{-1}(A)$ yielding an explicit weight-`8` codeword in $C_{(2, 15, 8, 0)}$ (`7/7` parity checks), plus exact Rabin irreducibility of `7` additional Table 1 & Table 2 polynomials up to degree `30`.
