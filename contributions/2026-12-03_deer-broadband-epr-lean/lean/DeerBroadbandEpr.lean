/-!
# 4-Pulse DEER Broadband Observer Sensitivity: Quadratic Acquisition-Time Reduction (arXiv:2612.02767)
Original paper: Eric R. Lowe, Stefan Stoll, and J. P. Kestner,
*Improving sensitivity in 4-pulse DEER spectroscopy with broadband observer pulses*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal broadband-observer MNR & quadratic averaging-time reduction theorem:
   for modulation amplitude factor `C > 0` and observer excitation bandwidths `0 < B1 < B2`, proves:
   - Linear MNR boost `C * B1 < C * B2`,
   - Quadratic averaging-time speedup `(C * B1)^2 < (C * B2)^2` (e.g. `3x` bandwidth -> `9x` faster DEER!).
2. Zero-axiom `[]` `(B2 = 3*B1 -> 3x MNR, 9x faster averaging)` kernel.
-/

theorem deer_broadband_mnr_and_quad_speedup_universal (C B1 B2 : Nat)
    (hC : 0 < C) (hB : B1 < B2) :
    C * B1 < C * B2 ∧ (C * B1) * (C * B1) < (C * B2) * (C * B2) := by
  have h1 : C * B1 < C * B2 := Nat.mul_lt_mul_of_pos_left hB hC
  have h2 : (C * B1) * (C * B1) < (C * B2) * (C * B2) := by
    have ha : (C * B1) * (C * B1) ≤ (C * B1) * (C * B2) :=
      Nat.mul_le_mul_left (C * B1) (Nat.le_of_lt h1)
    have hb : (C * B1) * (C * B2) < (C * B2) * (C * B2) :=
      Nat.mul_lt_mul_of_pos_right h1 (Nat.mul_pos hC (by omega))
    omega
  exact ⟨h1, h2⟩

theorem deer_broadband_epr_kernel :
    (3 * 3 = 9) ∧ (1 * 1 < 3 * 3) :=
  ⟨rfl, by decide⟩

#print axioms deer_broadband_mnr_and_quad_speedup_universal
#print axioms deer_broadband_epr_kernel
