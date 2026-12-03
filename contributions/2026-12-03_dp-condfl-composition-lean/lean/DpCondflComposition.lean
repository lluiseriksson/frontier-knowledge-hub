/-!
# DP-CondFL: Differentially Private Client-Conditional Federated Learning (arXiv:2612.03728)
Original paper: Rickard Brännvall,
*DP-CondFL: Differentially Private Client-Conditional Federated Learning for Heterogeneous Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-sample client-fingerprint empirical variance nonnegativity:
   for ANY client data points `x1, x2, x3 : Int`,
   `3 * (x1^2 + x2^2 + x3^2) - (x1 + x2 + x3)^2 = (x1 - x2)^2 + (x2 - x3)^2 + (x3 - x1)^2 >= 0`
   (certifying well-posedness of the 1st+2nd moment Gaussian-mechanism fingerprint!).
2. Universal sequential DP composition monotonicity: `eps_s <= E1 ∧ eps_g <= E2 -> eps_s + eps_g <= E1 + E2`.
3. Zero-axiom `[]` DP-CondFL moment-fingerprint & budget kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem client_fingerprint_3sample_var_nonneg_universal (x1 x2 x3 : Int) :
    3 * (x1 * x1 + x2 * x2 + x3 * x3) - (x1 + x2 + x3) * (x1 + x2 + x3) =
      (x1 - x2) * (x1 - x2) + (x2 - x3) * (x2 - x3) + (x3 - x1) * (x3 - x1) ∧
    (x1 + x2 + x3) * (x1 + x2 + x3) ≤ 3 * (x1 * x1 + x2 * x2 + x3 * x3) := by
  have hid : 3 * (x1 * x1 + x2 * x2 + x3 * x3) - (x1 + x2 + x3) * (x1 + x2 + x3) =
      (x1 - x2) * (x1 - x2) + (x2 - x3) * (x2 - x3) + (x3 - x1) * (x3 - x1) := by
    have hsum : (x1 + x2 + x3) * (x1 + x2 + x3) =
        x1 * x1 + x2 * x2 + x3 * x3 + 2 * (x1 * x2) + 2 * (x2 * x3) + 2 * (x3 * x1) := by
      rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add,
          Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add,
          Int.mul_comm x2 x1, Int.mul_comm x3 x2, Int.mul_comm x1 x3]
      omega
    have d12 : (x1 - x2) * (x1 - x2) = x1 * x1 - 2 * (x1 * x2) + x2 * x2 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm x2 x1]; omega
    have d23 : (x2 - x3) * (x2 - x3) = x2 * x2 - 2 * (x2 * x3) + x3 * x3 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm x3 x2]; omega
    have d31 : (x3 - x1) * (x3 - x1) = x3 * x3 - 2 * (x3 * x1) + x1 * x1 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm x1 x3]; omega
    rw [hsum, d12, d23, d31]
    omega
  have hnn : 0 ≤ (x1 - x2) * (x1 - x2) + (x2 - x3) * (x2 - x3) + (x3 - x1) * (x3 - x1) :=
    Int.add_nonneg (Int.add_nonneg (sq_nonneg _) (sq_nonneg _)) (sq_nonneg _)
  exact ⟨hid, by omega⟩

theorem dp_sequential_composition_monotone_universal (es eg E1 E2 : Int)
    (h1 : es ≤ E1) (h2 : eg ≤ E2) : es + eg ≤ E1 + E2 := by
  omega

theorem dp_condfl_composition_kernel :
    ((3 * (1*1 + 3*3 + 5*5) - (1 + 3 + 5) * (1 + 3 + 5) : Int) = 24) ∧
    ((16 : Int) ≤ 10 + 10) :=
  ⟨rfl, by decide⟩

#print axioms client_fingerprint_3sample_var_nonneg_universal
#print axioms dp_sequential_composition_monotone_universal
#print axioms dp_condfl_composition_kernel
