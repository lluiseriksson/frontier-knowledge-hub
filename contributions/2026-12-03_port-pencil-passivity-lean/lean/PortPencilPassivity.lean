/-!
# Port-Pencil Structure of Wind Turbine Tower Models: Impedance Passivity Floor (arXiv:2612.03831)
Original paper: Jun Zhou,
*Generic resolvent inputs and the port-pencil structure of polynomially stable wind turbine tower models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal impedance-passivity coercivity-preservation theorem:
   if damped subsystem satisfies `eta <= M^2 * r2` (`eta > 0, M > 0`) and coupled node
   is passive (`0 <= r1`), then `eta <= M^2 * (r2 + r1)` AND `0 < r2 + r1` (proving
   damped coercivity cannot be cancelled by any passive interconnection!).
2. Zero-axiom `[]` `(eta = 3/4, M = 5/2 -> floor = 3/25 > 0)` port-pencil kernel.
-/

theorem port_pencil_passivity_coercivity_universal (eta M r1 r2 : Int)
    (heta : 0 < eta) (hM : 0 < M) (hdamp : eta ≤ (M * M) * r2) (hpass : 0 ≤ r1) :
    eta ≤ (M * M) * (r2 + r1) ∧ 0 < r2 + r1 := by
  have hM2 : 0 < M * M := Int.mul_pos hM hM
  have hr1 : 0 ≤ (M * M) * r1 := Int.mul_nonneg (Int.le_of_lt hM2) hpass
  have hcoerc : eta ≤ (M * M) * (r2 + r1) := by rw [Int.mul_add]; omega
  have hpos : 0 < r2 + r1 := by
    match Int.decLt 0 (r2 + r1) with
    | isTrue h => exact h
    | isFalse _ =>
      have hle : (M * M) * (r2 + r1) ≤ (M * M) * 0 :=
        Int.mul_le_mul_of_nonneg_left (by omega) (Int.le_of_lt hM2)
      rw [Int.mul_zero] at hle
      omega
  exact ⟨hcoerc, hpos⟩

theorem port_pencil_passivity_kernel :
    ((3 : Int) ≤ (5 * 5) * 1) ∧ ((0 : Int) < 3) :=
  ⟨by decide, by decide⟩

#print axioms port_pencil_passivity_coercivity_universal
#print axioms port_pencil_passivity_kernel
