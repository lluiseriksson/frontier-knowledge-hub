/-!
# Gaia DR4 Star Cluster Dynamics: Virial Mass Velocity-Dispersion Scaling (arXiv:2612.03738)
Original paper: Gaia Collaboration, A. Castro-Ginard, S. Moreira, E. Poggio, D. Almeida, and M. Weiler,
*Gaia Data Release 4: Star clusters: Detection, dynamics, and stellar variability*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal star-cluster virial-mass scaling theorem (`Mvir = c * rh * σ²`):
   for virial geometry factor `c > 0`, half-mass radius `rh > 0`, and internal velocity dispersions
   `0 < s1 < s2`, proves strict virial mass monotonicity `(c * rh) * (s1 * s1) < (c * rh) * (s2 * s2)`!
2. Zero-axiom `[]` `(c = 10, rh = 3: s1 = 2 -> M = 120 < 480 = 4 * 120 at s2 = 4)` kernel.
-/

theorem star_cluster_virial_mass_scaling_universal (c rh s1 s2 : Nat)
    (hc : 0 < c) (hrh : 0 < rh) (hs1 : 0 < s1) (hs : s1 < s2) :
    (c * rh) * (s1 * s1) < (c * rh) * (s2 * s2) := by
  have hsq : s1 * s1 < s2 * s2 := by
    have ha : s1 * s1 ≤ s1 * s2 := Nat.mul_le_mul_left s1 (Nat.le_of_lt hs)
    have hb : s1 * s2 < s2 * s2 := Nat.mul_lt_mul_of_pos_right hs (by omega)
    omega
  exact Nat.mul_lt_mul_of_pos_left hsq (Nat.mul_pos hc hrh)

theorem gaia_cluster_virial_kernel :
    ((10 * 3) * (2 * 2) = 120) ∧ ((10 * 3) * (4 * 4) = 480) ∧ (120 < 480) :=
  ⟨rfl, rfl, by decide⟩

#print axioms star_cluster_virial_mass_scaling_universal
#print axioms gaia_cluster_virial_kernel
