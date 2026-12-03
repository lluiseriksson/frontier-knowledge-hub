/-!
# Repeating Partial TDE Candidate `AT2021mhg`: Exact Periodic Recurrence Schedule (arXiv:2612.03286)
Original paper: Zhang XueGuang,
*A new candidate for repeating partial tidal disruption events in `AT2021mhg`*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal repeating partial-TDE recurrence theorem (`t(k) = t0 + k * P`):
   for orbital recurrence period `P > 0` and flare indices `k1 < k2`, proves exact adjacent gap
   `t(k1 + 1) - t(k1) = P` AND multi-orbit separation `t(k2) - t(k1) = (k2 - k1) * P > 0`!
2. Zero-axiom `[]` `(t0 = 59350, P = 695 d -> flare 1 at 60045, flare 2 at 60740, span = 1390 d)` kernel.
-/

def flareEpoch (t0 P k : Nat) : Nat := t0 + k * P

theorem repeating_tde_recurrence_schedule_universal (t0 P k1 k2 : Nat)
    (hP : 0 < P) (hk : k1 < k2) :
    flareEpoch t0 P (k1 + 1) - flareEpoch t0 P k1 = P ∧
    flareEpoch t0 P k2 - flareEpoch t0 P k1 = (k2 - k1) * P ∧
    flareEpoch t0 P k1 < flareEpoch t0 P k2 := by
  simp only [flareEpoch]
  have h1 : (k1 + 1) * P = k1 * P + P := by simp only [Nat.add_mul, Nat.one_mul]
  have h2 : k2 * P - k1 * P = (k2 - k1) * P := (Nat.mul_sub_right_distrib k2 k1 P).symm
  have h3 : k1 * P < k2 * P := Nat.mul_lt_mul_of_pos_right hk hP
  rw [h1]
  exact ⟨by omega, by omega, by omega⟩

theorem at2021mhg_rptde_kernel :
    flareEpoch 59350 695 1 = 60045 ∧ flareEpoch 59350 695 2 = 60740 ∧ (60740 - 59350 = 2 * 695) :=
  ⟨rfl, rfl, rfl⟩

#print axioms repeating_tde_recurrence_schedule_universal
#print axioms at2021mhg_rptde_kernel
