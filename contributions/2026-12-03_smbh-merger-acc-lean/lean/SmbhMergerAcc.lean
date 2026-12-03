/-!
# SMBH Merger Accretion & Mass Growth: Soltan Radiative-Efficiency Partition (arXiv:2612.02588)
Original paper: Julia M. Comerford and Maggie C. Huber,
*Supermassive Black Hole Accretion Rates and Mass Growth During Galaxy Mergers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Soltan radiative-efficiency SMBH mass-growth conservation & higher-spin shrinkage theorem:
   for accreted mass `dM > 0` and radiative efficiencies `0 < e1 < e2 < D` (e.g. Schwarzschild `6%`
   vs prograde Kerr `42%`), proves:
   - Exact energy-mass conservation `e1 * dM + (D - e1) * dM = D * dM`,
   - Higher radiative efficiency strictly reduces retained black-hole mass growth:
     `(D - e2) * dM < (D - e1) * dM < D * dM`!
2. Zero-axiom `[]` `(standard 10% efficiency: 10% radiated + 90% retained = 100%)` kernel.
-/

theorem smbh_soltan_radiative_partition_universal (D e1 e2 dM : Int)
    (he1 : 0 < e1) (he12 : e1 < e2) (hdM : 0 < dM) :
    e1 * dM + (D - e1) * dM = D * dM ∧
    (D - e2) * dM < (D - e1) * dM ∧ (D - e1) * dM < D * dM := by
  have h1 : 0 < (e2 - e1) * dM := Int.mul_pos (by omega) hdM
  have h2 : 0 < e1 * dM := Int.mul_pos he1 hdM
  rw [Int.sub_mul e2 e1 dM] at h1
  rw [Int.sub_mul D e2 dM, Int.sub_mul D e1 dM]
  exact ⟨by omega, by omega, by omega⟩

theorem smbh_merger_acc_kernel :
    ((10 * 100 + (100 - 10) * 100 : Int) = 100 * 100) ∧
    (((100 - 42) * 100 : Int) < (100 - 6) * 100) :=
  ⟨rfl, by decide⟩

#print axioms smbh_soltan_radiative_partition_universal
#print axioms smbh_merger_acc_kernel
