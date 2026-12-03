/-!
# Mobile mmWave Beam Coherence Time: Inter-Path Differential Doppler (arXiv:2612.03614)
Original paper: Mohaned Chraiti, Ozgur Ercetin, and Ali Ghrayeb,
*Revisiting Beam Coherence Time for Mobile mmWave: Inter-Path Differential Doppler*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-path differential-Doppler beamforming gain collapse: even with zero
   angular misalignment, phase drift from constructive (`c = +D`) to destructive
   (`c = -D`) reduces coherent power from `(a1 + a2)^2` to `(a1 - a2)^2` by exact
   `4 * a1 * a2 > 0` (`a1, a2 > 0`).
2. Universal two-path phase-envelope bracket: for any phase cosine `-D <= c <= D`
   and nonnegative amplitudes `a1, a2 >= 0`,
   `D * (a1 - a2)^2 <= D * (a1^2 + a2^2) + 2 * c * (a1 * a2) <= D * (a1 + a2)^2`.
3. Zero-axiom `[]` `(a1=4/5, a2=3/5)` 49x power-collapse kernel.
-/

theorem multipath_differential_doppler_collapse_universal (a1 a2 : Int)
    (h1 : 0 < a1) (h2 : 0 < a2) :
    (a1 + a2) * (a1 + a2) - (a1 - a2) * (a1 - a2) = 4 * (a1 * a2) ∧
    (a1 - a2) * (a1 - a2) < (a1 + a2) * (a1 + a2) := by
  have hid : (a1 + a2) * (a1 + a2) - (a1 - a2) * (a1 - a2) = 4 * (a1 * a2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : a2 * a1 = a1 * a2 := Int.mul_comm a2 a1
    rw [hc]
    omega
  have hpos : 0 < a1 * a2 := Int.mul_pos h1 h2
  exact ⟨hid, by omega⟩

theorem multipath_phase_envelope_bracket_universal (D c a1 a2 : Int)
    (ha1 : 0 ≤ a1) (ha2 : 0 ≤ a2) (hcl : -D ≤ c) (hcu : c ≤ D) :
    D * ((a1 - a2) * (a1 - a2)) ≤ D * (a1 * a1 + a2 * a2) + 2 * (c * (a1 * a2)) ∧
    D * (a1 * a1 + a2 * a2) + 2 * (c * (a1 * a2)) ≤ D * ((a1 + a2) * (a1 + a2)) := by
  have hp : 0 ≤ a1 * a2 := Int.mul_nonneg ha1 ha2
  have hlo : (-D) * (a1 * a2) ≤ c * (a1 * a2) := Int.mul_le_mul_of_nonneg_right hcl hp
  have hhi : c * (a1 * a2) ≤ D * (a1 * a2) := Int.mul_le_mul_of_nonneg_right hcu hp
  rw [Int.neg_mul] at hlo
  have eminus : D * ((a1 - a2) * (a1 - a2)) = D * (a1 * a1 + a2 * a2) - 2 * (D * (a1 * a2)) := by
    have hsq : (a1 - a2) * (a1 - a2) = (a1 * a1 + a2 * a2) - 2 * (a1 * a2) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have hc : a2 * a1 = a1 * a2 := Int.mul_comm a2 a1
      rw [hc]
      omega
    rw [hsq, Int.mul_sub, Int.mul_left_comm D 2 (a1 * a2)]
  have eplus : D * ((a1 + a2) * (a1 + a2)) = D * (a1 * a1 + a2 * a2) + 2 * (D * (a1 * a2)) := by
    have hsq : (a1 + a2) * (a1 + a2) = (a1 * a1 + a2 * a2) + 2 * (a1 * a2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have hc : a2 * a1 = a1 * a2 := Int.mul_comm a2 a1
      rw [hc]
      omega
    rw [hsq, Int.mul_add, Int.mul_left_comm D 2 (a1 * a2)]
  rw [eminus, eplus]
  exact ⟨by omega, by omega⟩

theorem mmwave_differential_doppler_kernel :
    (((4 : Int) + 3) * (4 + 3) = 49) ∧
    (((4 : Int) - 3) * (4 - 3) = 1) ∧
    (49 - 1 = 4 * ((4 : Int) * 3)) :=
  ⟨rfl, rfl, rfl⟩

#print axioms multipath_differential_doppler_collapse_universal
#print axioms multipath_phase_envelope_bracket_universal
#print axioms mmwave_differential_doppler_kernel
