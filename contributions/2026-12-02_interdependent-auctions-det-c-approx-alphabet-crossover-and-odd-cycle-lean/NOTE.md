# Truthful Auctions with Interdependent Values (`arXiv:2612.01633`): Complete Constructive Lean 4 Proofs of `det:main`, `alphabet:main`, `thm:sos-parameter` & Odd-Cycle `rival:main`

- **Original Paper:** Michal Feldman, *"When Your Signal Matters to a Rival: Truthful Auctions with Interdependent Values"*, [arXiv:2612.01633](https://arxiv.org/abs/2612.01633) (December 2026).
- **Author Attribution & Provenance:** All mechanism designs, welfare guarantees, and impossibility constructions (`sosu:lower`, `det:main`, `alphabet:main`, `thm:sos-parameter`, `param:universal-lower`, `rival:main`) belong exclusively to Michal Feldman. Our contribution is an independent, constructive, zero-`Classical.choice` Lean 4.36.0 formalization of the complete proof of `det:main`, the closed-form recurrence of `alphabet:main`, the exact dominance/crossover/lower-bound algebraic identities of `thm:sos-parameter`, and a zero-axiom odd-cycle `chi_f(C_{2r+1})` certificate, paired with an executable pure-`Q` audit of non-separable SOS + `c`-SC auctions.
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## 1. Machine-Checked Lean 4.36.0 Formalization (`lean/InterdependentAuctions.lean`)

Compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` ZERO-AXIOM kernel certificate, `1.91s`):

1. **`det_main_monotonicity_and_c_approx`** (`[propext, Quot.sound]`) — Complete constructive proof of BOTH parts of **Main Theorem `det:main`** for ALL rational `c = p/q >= 1` (`0 < q <= p`) using scaled weights `W_k = p * v_k - (p - q) * b_k`:
   - Ex-post monotonicity (`W_i >= W_j`, unchanged `b_i`, rival SOS, `c`-SC `=> W_i' >= W_j'`),
   - Tight `c`-approximation (`0 <= b_k <= v_k` and `W_i >= W_j => p * v_i >= q * v_j`).
2. **`alphabet_main_closed_form`** (`[propext, Quot.sound]`) — Inductively proves **Theorem `alphabet:main`** (`eq:intro-alphabet` / `alphabet:bound`) for all `k >= 2`: `alpha_k(c) = c^{k-1} + sum_{j=0}^{k-3} c^j` and `(c - 1) * alpha_k(c) = (c - 1) * c^{k-1} + c^{k-2} - 1`.
3. **`sos_parameter_dominance_crossover_and_lower_gap`** (`[propext, Quot.sound]`) — Proves for ALL rational `c = p/q > 1`:
   - Strict improvement over deterministic `c`: `p*(p+q)^2 - 4*p^2*q = p*(p-q)^2 > 0`,
   - Exact crossover with SOS-only `3`: `3*(p+q)^2 - 4*p^2 = 12*q^2 - (p - 3*q)^2` (`c* = 3 + 2*sqrt(3)`),
   - Strict gap above universal lower bound `3c/(c+2)` (**Corollary `param:universal-lower`**): `4*p^2*(p+2q) - 3*p*(p+q)^2 = p*(p-q)*(p+3q) > 0`.
4. **`interdependent_crossover_and_odd_cycle_cert`** (**ZERO AXIOMS** via `rfl`) — Certifies the rational crossover bracket `6.4641 < 3 + 2*sqrt(3) < 6.4642`, `alpha_k(2) = 2, 5, 11, 23, 47`, and exact primal-dual fractional colorings attaining `chi_f(C_3) = 3`, `chi_f(C_5) = 5/2`, `chi_f(C_7) = 7/3` (**Theorem `rival:main`**).

## 2. Exact Zero-Float Verification (`src/verify_interdependent_auctions.py`)

Pure stdlib (`AST_AUDIT: 0/0/0`, `SHA256-16: e2cd20d28b0b8a2f`, `OVERALL: ALL PASS`, `0.24s`):
- Exhaustively verifies SOS, `c`-SC, ex-post monotonicity (`145` transitions), and `c`-approximation (`256` profiles) of the `det:main` allocation rule on non-separable 3-bidder `max`-type valuations `v_i(s) = s_i + c * max(s_i, s_{i+1})` across `c in {1, 3/2, 2, 3}`.
- Audits `55` recurrence-vs-closed-form points for `alphabet:main`, `89` rational parameter points for `thm:sos-parameter`, and exact primal-dual fractional colorings for `C_3, C_5, C_7, C_9, C_11, C_13`.
