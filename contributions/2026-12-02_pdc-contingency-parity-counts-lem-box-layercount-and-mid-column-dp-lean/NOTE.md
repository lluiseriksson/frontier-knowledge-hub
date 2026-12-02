# Parity Counts for Exact Bit-by-Bit PDC Sampling of Contingency Tables (`arXiv:2612.00437`): Complete Constructive Lean 4 Proofs of `lem:box` & `thm:layercount` + Executable Layer-DP & `lem:inv` Audit

- **Original Paper:** Stephen DeSalvo, *"Parity counts for exact bit-by-bit PDC sampling of contingency tables"*, [arXiv:2612.00437](https://arxiv.org/abs/2612.00437) (December 2026).
- **Author Attribution & Provenance:** All definitions, the binary-layer DP recurrence (`def:layerdp`, `eq:layercount`), parity-restricted counts (`cor:parity`), backward/mid-column/forward bit-by-bit conditional tables (`eq:n01sigma`, `lem:inv`), and `lem:box` / `thm:layercount` belong exclusively to Stephen DeSalvo. Our contribution is an independent, constructive, zero-`Classical.choice` Lean 4.36.0 formalization of `lem:box`, both cardinality bounds and the binary-layer bijection of `thm:layercount`, and a zero-axiom `ex:2x2` certificate, plus a full first-principles pure-integer implementation of the layer DP and mid-column `lem:inv` conditional counts verified against exhaustive contingency-table enumeration.
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## 1. Machine-Checked Lean 4.36.0 Formalization (`lean/PDCContingencyParity.lean`)

Compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` ZERO-AXIOM kernel certificate, `< 3s`):

1. **`lem_box_residual_invariant`** (`[propext, Quot.sound]`) — Complete constructive proof of **Lemma `lem:box`**: if `2^ell * a <= r <= 2^ell * a + n * (2^ell - 1)` and `rho <= min(a, n)` with `rho % 2 = a % 2`, then `a' = (a - rho) / 2` divides cleanly (`2 * a' = a - rho`) and satisfies `2^(ell+1) * a' <= r <= 2^(ell+1) * a' + n * (2^(ell+1) - 1)`.
2. **`thm_layercount_box_width_and_parity_count`** (`[propext, Quot.sound]`) — Complete constructive proof of BOTH combinatorial cardinality bounds of **Theorem `thm:layercount`**:
   - Any two integers `a1, a2` in the level-`ell` box for `(r, n)` (`n >= 1`) satisfy `a2 < a1 + n` (at most `n` values per row, yielding `|A_ell| <= n^m * m^{n-1}`),
   - Exact count of same-parity integers in `{0, ..., n}` satisfies `countSameParity p n <= n / 2 + 1` via exact 2-step recurrence (yielding `K'_ell <= (floor(n/2)+1)^m * (floor(m/2)+1)^{n-1}`).
3. **`binary_layer_bijection_and_margin_decomposition`** (`[propext, Quot.sound]`) — Proves exact invertibility `recombineRow (lsbRow row) (halfRow row) = row` and exact margin decomposition `rowSum row = rowSum (lsbRow row) + 2 * rowSum (halfRow row)` for every nonnegative integer row.
4. **`ex_2x2_layer_dp_and_parity_cert`** (**ZERO AXIOMS** via `rfl`) — Certifies **Example `ex:2x2`** (`r = c = (3, 2)`): exact `|T| = 1*2 + 1*1 = 3` and `Sigma(O={(1,1)}) = 1` matching the 3 tables `[[1,2],[2,0]]`, `[[2,1],[1,1]]`, `[[3,0],[0,2]]`.

## 2. Exact Zero-Float Verification (`src/verify_pdc_contingency_parity.py`)

Pure stdlib (`AST_AUDIT: 0/0/0`, `SHA256-16: d514058a4d0b37ec`, `OVERALL: ALL PASS`, `0.17s`):
- Implements the complete layer DP (`eq:layercount`), checks **Lemma `lem:box`** on every transition, verifies `|A_ell| <= n^m m^{n-1}` and `K'_ell <= (n//2+1)^m (m//2+1)^{n-1}`, and verifies **100% exact agreement** of `C_0(r, c)`, **Corollary `cor:parity`** (`Sigma(r, c, O)`), and **Lemma `lem:inv`** (`N^{(j)}_{01}, G_j, H^b_j` at every cell along column-major traversal) against brute-force table enumeration on:
  - `ex_2x2` (`r = c = (3, 2)`): `|T| = 3`, `Sigma(O) = 1`, `4/4` cells;
  - `2x3` (`r = (5, 4), c = (3, 3, 3)`): `|T| = 12`, `Sigma(O) = 3`, `6/6` cells;
  - `3x3` (`r = c = (4, 3, 3)`): `|T| = 65`, `Sigma(O) = 22`, `9/9` cells;
  - `2x2_large` (`r = (15, 10), c = (12, 13)`): `|T| = 11`, `Sigma(O) = 5`, `4/4` cells.
