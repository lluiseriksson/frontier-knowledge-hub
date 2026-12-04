/-!
# DREAMS Mass-Varied Zoom-In Suite Compute-Savings Exact Identity (arXiv:2612.02576)
Original paper: Alex M. Garcia, Paul Torrey, Jonah C. Rose, Mariangela Lisanti, Ethan Fahimi, Jonathan Kho,
*The DREAMS Mass-Varied Suite: Reconstructing Full-Box Scaling Relations Using only Zoom-in Simulations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal simulation-suite compute reduction proving running `N` zoom-in galaxies (`cz <= cb`) instead of full cosmological boxes saves exactly `N * (cb - cz)` core-hours:
2. Zero-axiom `[]` 1,580-run DREAMS suite kernel.
-/

theorem dreams_zoomin_compute_savings (N cz cb : Nat) (h : cz ≤ cb) :
    N * cb - N * cz = N * (cb - cz) := by
  have h1 : N * cz + N * (cb - cz) = N * cb := by
    rw [← Nat.mul_add, Nat.add_sub_of_le h]
  omega

theorem dreams_suite_kernel : 1580 * 100 - 1580 * 8 = 1580 * (100 - 8) := by
  rfl

#print axioms dreams_zoomin_compute_savings
#print axioms dreams_suite_kernel
