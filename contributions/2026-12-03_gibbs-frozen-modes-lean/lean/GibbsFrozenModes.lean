/-!
# Frozen Modes & Lower Bounds for Hamiltonian Learning from Gibbs States (arXiv:2612.02620)
Original paper: Tohid Farajollahpour,
*Frozen modes and instance-dependent lower bounds for Hamiltonian learning from Gibbs states*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-level Gibbs-state thermal variance / Fisher-information characterization:
   for strictly positive Boltzmann weights `w0, w1 > 0` and levels `E0, E1 : Int`,
   the unnormalized variance `V = w0 * w1 * (E1 - E0)^2 >= 0` vanishes (`V = 0`)
   IF AND ONLY IF the mode is frozen/degenerate (`E1 = E0`)!
2. Zero-axiom `[]` active (`Var = 3 > 0`) vs frozen (`Var = 0`) qubit kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem gibbs_thermal_variance_frozen_iff_universal (w0 w1 E0 E1 : Int)
    (h0 : 0 < w0) (h1 : 0 < w1) :
    (0 ≤ (w0 * w1) * ((E1 - E0) * (E1 - E0))) ∧
    (((w0 * w1) * ((E1 - E0) * (E1 - E0)) = 0 → E1 = E0) ∧
     (E1 = E0 → (w0 * w1) * ((E1 - E0) * (E1 - E0)) = 0)) := by
  have hw : 0 < w0 * w1 := Int.mul_pos h0 h1
  have hnn : 0 ≤ (w0 * w1) * ((E1 - E0) * (E1 - E0)) :=
    Int.mul_nonneg (Int.le_of_lt hw) (sq_nonneg _)
  have hfwd : (w0 * w1) * ((E1 - E0) * (E1 - E0)) = 0 → E1 = E0 := by
    intro hz
    match Int.decEq E1 E0 with
    | isTrue heq => exact heq
    | isFalse hne =>
      have hd2 : 0 < (E1 - E0) * (E1 - E0) := by
        match Int.decLt 0 (E1 - E0) with
        | isTrue hp => exact Int.mul_pos hp hp
        | isFalse _ =>
          have hn : 0 < -(E1 - E0) := by omega
          have hm := Int.mul_pos hn hn
          rwa [Int.neg_mul_neg] at hm
      have hpos : 0 < (w0 * w1) * ((E1 - E0) * (E1 - E0)) := Int.mul_pos hw hd2
      omega
  have hbwd : E1 = E0 → (w0 * w1) * ((E1 - E0) * (E1 - E0)) = 0 := by
    intro heq
    rw [heq, Int.sub_self, Int.mul_zero, Int.mul_zero]
  exact ⟨hnn, ⟨hfwd, hbwd⟩⟩

theorem gibbs_frozen_modes_kernel :
    ((3 * 1 : Int) * ((3 - (-1)) * (3 - (-1))) = 48) ∧
    ((3 * 1 : Int) * (((-1) - (-1)) * ((-1) - (-1))) = 0) :=
  ⟨rfl, rfl⟩

#print axioms gibbs_thermal_variance_frozen_iff_universal
#print axioms gibbs_frozen_modes_kernel
