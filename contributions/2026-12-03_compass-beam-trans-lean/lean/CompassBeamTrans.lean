/-!
# `COMPASS` Particle Accelerator Commissioning: Two-Stage Beam Transmission Bound (arXiv:2612.01675)
Original paper: Junsheng Wang, Zhijun Wang, Xiaolong Chen, Penghui Shao, Xunye Cai, and Yuchen Wang,
*COMPASS: Physics-aware adaptive autonomy for particle accelerator commissioning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-stage beamline transmission theorem (`T1 = n1 / D`, `T2 = n2 / D`, `0 < n1, n2 < D`):
   proves cleared-denominator strict cascade attenuation below BOTH stages:
   `0 < n1 * n2`, `n1 * n2 < n1 * D` (i.e. `T1 * T2 < T1`), AND `n1 * n2 < n2 * D` (i.e. `T1 * T2 < T2`)!
2. Zero-axiom `[]` `(T1 = 90%, T2 = 80% -> T_tot = 72% < 80% < 90%)` kernel.
-/

theorem compass_beam_transmission_cascade_universal (n1 n2 D : Nat)
    (h1p : 0 < n1) (h2p : 0 < n2) (h1 : n1 < D) (h2 : n2 < D) :
    0 < n1 * n2 ∧ n1 * n2 < n1 * D ∧ n1 * n2 < n2 * D := by
  have ha : n1 * n2 < n1 * D := Nat.mul_lt_mul_of_pos_left h2 h1p
  have hb : n2 * n1 < n2 * D := Nat.mul_lt_mul_of_pos_left h1 h2p
  rw [Nat.mul_comm n2 n1] at hb
  exact ⟨Nat.mul_pos h1p h2p, ha, hb⟩

theorem compass_beam_trans_kernel :
    (90 * 80 < 90 * 100) ∧ (90 * 80 < 80 * 100) :=
  ⟨by decide, by decide⟩

#print axioms compass_beam_transmission_cascade_universal
#print axioms compass_beam_trans_kernel
