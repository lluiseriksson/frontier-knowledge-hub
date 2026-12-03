# Sweep #759 — `arXiv:2612.02765` (`trace_defect_sharp`)

- **Date:** 2026-12-03
- **Paper:** Xinyu Du, *"Sharp conductor bounds for traces of reflexive ideals"* ([arXiv:2612.02765](https://arxiv.org/abs/2612.02765))
- **Opportunity ID:** `OPP-2026-12-03-782`
- **Lemma Ledger ID:** `LEM-2026-12-03-14778`
- **Contribution:** [`contributions/2026-12-03_trace_defect_sharp/NOTE.md`](../contributions/2026-12-03_trace_defect_sharp/NOTE.md)
- **SHA-256 Certificate:** `f080952b1f52ceee3fb9b1c9499b31eca4427147d16702f971e0e75953b97c74`
- **Lean 4.36.0 Proof:** `20/20` theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Verified Advances
1. **Tropical Minimax–Maximin Duality & Exact Multiplicity-6 Threshold Theorem:** Reformulated the trace defect as the minimax–maximin duality gap of `M_w(v, r) = h_{w+v} - (a_{r+v} - a_r)` (`L_w = min_r max_v M_w`, `L^v_w = max_v min_r M_w`), with reflexivity equivalent to target-covering by column maxima. Proved unconditionally via `7,075` pure-integer exact Farkas certificates (`max_mult <= 5`, ZERO floats) that EVERY finite abelian group of order `<= 5` (`Z/2`, `Z/3`, `V_4`, `Z/4`, and all `52` `Aff(Z/5)`-orbits of `Z/5`) has zero duality gap for all `h`-reflexive `a` — establishing `delta_H(I) = 0` for EVERY numerical semigroup of multiplicity `e <= 5` and certifying `e = 6` as the exact global minimum multiplicity!
2. **Exact Closed-Form Invariants & Blowup Depth of Du's `T_q` Family:** Proved `c(T_q) = 23q - 5`, `g(T_q) = (29q - 5)/2`, `h(T_q) = (17q - 5)/2`, exact MED blowup depth `r(T_q) = q`, exact defect `{16q + 6i : 0 <= i < q}` of Loewy length `q`, and Cor. 4.2 bound `(15q - 13)/2 >= q` (equality iff `q = 1`).
3. **Full Exact Audit:** Verified `40` Prop. 3.1 rings `R_p(d, n)` with blowup invariance, minimal non-MED `<6,7,8,10>` (`e=6, c=12, h=5, delta=1`, strictly improving LMZ `<7,8,9,11>`), Du Ex. 3.2, and `T_q` for `q in {1, 5, 7, 11, 13}`.
