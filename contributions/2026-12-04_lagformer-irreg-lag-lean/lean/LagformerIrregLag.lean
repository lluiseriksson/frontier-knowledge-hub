/-!
# LagFormer Irregular Time-Series Pairwise-Lag Telescoping Identity (arXiv:2612.01103)
Original paper: Tejas Lohia, Matthew Graham, Andrew Drake, Ashish Mahabal,
*LagFormer: Regressing Periods from Sparse, Irregularly Sampled Series*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal irregular-lag identity proving consecutive inter-observation lags across any three ordered irregular timestamps (`t0 <= t1` and `t1 <= t2`) sum exactly to the outer lag (`(t2 - t1) + (t1 - t0) = t2 - t0`):
2. Zero-axiom `[]` `(5, 19, 42)` LagFormer kernel.
-/

theorem lagformer_lag_add (t0 t1 t2 : Nat) (h1 : t0 ≤ t1) (h2 : t1 ≤ t2) :
    (t2 - t1) + (t1 - t0) = t2 - t0 := by
  omega

theorem lagformer_kernel : (42 - 19) + (19 - 5) = 37 ∧ 42 - 5 = 37 := by
  exact ⟨rfl, rfl⟩

#print axioms lagformer_lag_add
#print axioms lagformer_kernel
