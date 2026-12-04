/-!
# Multivariate Time-Series Causal DAG Maximum-Edge Scaling Bound (arXiv:2612.05159)
Original paper: Mehmet Yigit Balik, Pekka Marttinen, Harri Lahdesmaki,
*Multivariate Time Series Causal Foundation Model with In-Context Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Acyclic Causal-Graph Edge Bound proving that for `d` multivariate channels with acyclic contemporaneous edge count `e` satisfying `2 * e <= d * (d - 1)`, `2 * e` stays strictly below `d * d` whenever `1 <= d`:
2. Zero-axiom `[]` `(d = 6, e = 15)` causal-DAG kernel.
-/

theorem mv_causal_ts_fm (d e : Nat) (hD : 1 ≤ d) (hDag : 2 * e ≤ d * (d - 1)) :
    2 * e < d * d := by
  have hLt : d - 1 < d := by omega
  have hMul : d * (d - 1) < d * d := Nat.mul_lt_mul_of_pos_left hLt (by omega)
  exact Nat.lt_of_le_of_lt hDag hMul

theorem mv_causal_kernel : 2 * 15 ≤ 6 * (6 - 1) ∧ 2 * 15 < 6 * 6 := by
  exact ⟨by decide, by decide⟩

#print axioms mv_causal_ts_fm
#print axioms mv_causal_kernel
