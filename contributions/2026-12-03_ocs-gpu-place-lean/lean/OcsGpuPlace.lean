/-!
# GPU Collective Communication over Reconfigurable Optical Networks: `OCS` Reconfiguration Bound (arXiv:2612.02749)
Original paper: Jiaheng Xiong and Qiaolun Zhang,
*Optimal GPU Placement for Collective Communication over Reconfigurable Optical Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal OCS reconfiguration-latency savings theorem (`T = N * Tsw + Ttx`):
   for positive switch reconfiguration penalty `Tsw > 0`, fixed optical transfer time `Ttx`,
   and reduced switch count `Nopt < Nbase`, proves strictly shorter collective latency
   `Nopt * Tsw + Ttx < Nbase * Tsw + Ttx` AND exact saved waiting time `(Nbase - Nopt) * Tsw`!
2. Zero-axiom `[]` `(Tsw = 20, Ttx = 500: Nopt = 2 -> 540 ms < 700 ms at Nbase = 10, saves 160 ms)` kernel.
-/

theorem ocs_gpu_placement_reconf_savings_universal (Tsw Ttx Nopt Nbase : Nat)
    (hsw : 0 < Tsw) (hopt : Nopt < Nbase) :
    Nopt * Tsw + Ttx < Nbase * Tsw + Ttx ∧
    (Nbase * Tsw + Ttx) - (Nopt * Tsw + Ttx) = (Nbase - Nopt) * Tsw := by
  have hlt : Nopt * Tsw < Nbase * Tsw := Nat.mul_lt_mul_of_pos_right hopt hsw
  have hsub : Nbase * Tsw - Nopt * Tsw = (Nbase - Nopt) * Tsw := (Nat.mul_sub_right_distrib Nbase Nopt Tsw).symm
  exact ⟨by omega, by omega⟩

theorem ocs_gpu_place_kernel :
    (2 * 20 + 500 = 540) ∧ (10 * 20 + 500 = 700) ∧ (540 < 700) :=
  ⟨rfl, rfl, by decide⟩

#print axioms ocs_gpu_placement_reconf_savings_universal
#print axioms ocs_gpu_place_kernel
