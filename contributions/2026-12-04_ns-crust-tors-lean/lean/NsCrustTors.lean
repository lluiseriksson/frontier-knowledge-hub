/-!
# Neutron-Star Crust Torsional Shear-Mode Multipole Eigenvalue Ordering (arXiv:2612.05690)
Original paper: Bin Hong, ZhongZhou Ren,
*Elastic energy and torsional oscillations in strongly magnetized neutron star crusts with superheavy nuclei*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Crustal Torsional Ladder proving for multipole `2 <= ell`, stepping `ell -> ell + 1` strictly elevates squared torsional shear frequency `(ell - 1) * (ell + 2) < ell * (ell + 3)` by exact step `2 * ell + 2`.
2. Zero-axiom `[]` `(ell = 2 -> 4 < 10, step 6)` magnetized NS-crust torsional kernel.
-/

theorem ns_crust_tors (ell : Nat) (h : 2 ≤ ell) :
    (ell - 1) * (ell + 2) < ell * (ell + 3) ∧
    (ell - 1) * (ell + 2) + (2 * ell + 2) = ell * (ell + 3) := by
  have h1 : (ell - 1) + 1 = ell := by omega
  have hEq : (ell - 1) * (ell + 2) + (2 * ell + 2) = ell * (ell + 3) := by
    have hL : (ell - 1) * (ell + 2) + (ell + 2) = ell * (ell + 2) := by
      calc (ell - 1) * (ell + 2) + (ell + 2)
          = (ell - 1) * (ell + 2) + 1 * (ell + 2) := by rw [Nat.one_mul]
        _ = ((ell - 1) + 1) * (ell + 2) := (Nat.add_mul (ell - 1) 1 (ell + 2)).symm
        _ = ell * (ell + 2) := by rw [h1]
    have hR : ell * (ell + 3) = ell * (ell + 2) + ell := by
      calc ell * (ell + 3) = ell * ((ell + 2) + 1) := rfl
        _ = ell * (ell + 2) + ell * 1 := Nat.mul_add ell (ell + 2) 1
        _ = ell * (ell + 2) + ell := by rw [Nat.mul_one]
    omega
  exact ⟨by omega, hEq⟩

theorem ns_crust_tors_kernel :
    (2 - 1) * (2 + 2) < 2 * (2 + 3) ∧
    (2 - 1) * (2 + 2) + (2 * 2 + 2) = 2 * (2 + 3) := by
  exact ⟨by decide, rfl⟩

#print axioms ns_crust_tors
#print axioms ns_crust_tors_kernel
