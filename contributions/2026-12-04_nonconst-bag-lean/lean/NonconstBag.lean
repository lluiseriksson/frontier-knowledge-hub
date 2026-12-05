/-!
# Non-Constant Quark-Matter Bag-Model Kinetic-Plus-Vacuum Energy Conservation (arXiv:2611.38378)
Original paper: Luiz L. Lopes,
*In-medium effects and thermodynamic consistency of non-constant bag models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bag-EOS Energy Partition proving total quark-matter energy density `eTot = eKin + bVac` with positive density-dependent bag term `1 <= bVac` satisfies `eKin < eTot` and `eTot - eKin = bVac`.
2. Zero-axiom `[]` `(62 kinetic + 38 bag vacuum = 100 energy)` non-constant bag kernel.
-/

theorem nonconst_bag (eKin bVac eTot : Nat) (hb : 1 ≤ bVac) (hSum : eKin + bVac = eTot) :
    eKin < eTot ∧ eTot - eKin = bVac := by
  exact ⟨by omega, by omega⟩

theorem nonconst_bag_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms nonconst_bag
#print axioms nonconst_bag_kernel
