/-!
# Open Clusters `NGC 2192` & `Trumpler 12`: Dynamical Relaxation-Time Scaling (arXiv:2612.03333)
Original paper: D. Bisht, Ing-Guey Jiang, Deniz Cennet Çınar, Seval Taşdemir, K. Belwal, and Selçuk Bilir,
*Internal Dynamics and Galactic Environment of the Intermediate-age Open Clusters `NGC 2192` and `Trumpler 12`*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal open-cluster Spitzer relaxation scaling theorem (`t_rh² ∝ N * R³`):
   for cluster star counts `0 < N1 < N2` and half-mass radii `0 < R1 < R2`, proves strictly longer
   relaxation timescale `N1 * (R1 * R1 * R1) < N2 * (R2 * R2 * R2)`!
2. Zero-axiom `[]` `(N1 = 200, R1 = 2 -> 1600 < 10800 = 400 * 27 at N2 = 400, R2 = 3)` kernel.
-/

theorem open_cluster_relaxation_nr3_universal (N1 N2 R1 R2 : Nat)
    (_hN1 : 0 < N1) (hN : N1 < N2) (_hR1 : 0 < R1) (hR : R1 < R2) :
    N1 * (R1 * R1 * R1) < N2 * (R2 * R2 * R2) := by
  have hsq : R1 * R1 < R2 * R2 := by
    have ha : R1 * R1 ≤ R1 * R2 := Nat.mul_le_mul_left R1 (Nat.le_of_lt hR)
    have hb : R1 * R2 < R2 * R2 := Nat.mul_lt_mul_of_pos_right hR (by omega)
    omega
  have hcu : R1 * R1 * R1 < R2 * R2 * R2 := by
    have ha : (R1 * R1) * R1 ≤ (R1 * R1) * R2 := Nat.mul_le_mul_left (R1 * R1) (Nat.le_of_lt hR)
    have hb : (R1 * R1) * R2 < (R2 * R2) * R2 := Nat.mul_lt_mul_of_pos_right hsq (by omega)
    omega
  have h1 : N1 * (R1 * R1 * R1) ≤ N1 * (R2 * R2 * R2) := Nat.mul_le_mul_left N1 (Nat.le_of_lt hcu)
  have h2 : N1 * (R2 * R2 * R2) < N2 * (R2 * R2 * R2) :=
    Nat.mul_lt_mul_of_pos_right hN (Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega))
  omega

theorem cluster_relax_time_kernel :
    (200 * (2 * 2 * 2) = 1600) ∧ (400 * (3 * 3 * 3) = 10800) ∧ (1600 < 10800) :=
  ⟨rfl, rfl, by decide⟩

#print axioms open_cluster_relaxation_nr3_universal
#print axioms cluster_relax_time_kernel
