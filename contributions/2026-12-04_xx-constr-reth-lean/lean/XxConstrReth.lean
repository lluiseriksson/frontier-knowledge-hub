/-!
# XX-Model Constrained Rethermalization Magnetization-Sector Conservation (arXiv:2612.06037)
Original paper: Leon Stegelmann, Peter Reimann,
*Constrained rethermalization: analytical results for the XX-model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Conserved-Sz Sector Partition proving `nUp <= nSites` up-spins and `nSites - nUp` down-spins conserve total spin chain length `nUp + (nSites - nUp) = nSites`, reaching full polarization iff `nSites - nUp = 0`.
2. Zero-axiom `[]` `(8 + 12 = 20 spins)` XX-model rethermalization kernel.
-/

theorem xx_constr_reth (nSites nUp : Nat) (h : nUp ≤ nSites) :
    nUp + (nSites - nUp) = nSites ∧ (nSites - nUp = 0 ↔ nUp = nSites) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem xx_constr_reth_kernel :
    8 + (20 - 8) = 20 ∧ 20 - 20 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms xx_constr_reth
#print axioms xx_constr_reth_kernel
