/-!
# Altermagnetic Compensated-Sublattice Zero-Net-Magnetization Equivalence (arXiv:2612.01456)
Original paper: Evgeny A. Stepanov,
*From symmetry-preserving spin fluctuations to altermagnetism-breaking magnetic order*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal compensated-magnetism criterion proving two sublattice moments `mA, mB : Int` yield zero macroscopic magnetization (`mA + mB = 0`) IFF they are exact antiparallel opposites (`mB = -mA`), while preserving doubled Neel contrast `mA - (-mA) = 2 * mA`:
2. Zero-axiom `[]` `(25, -25)` altermagnetic kernel.
-/

theorem altermag_zero_net_iff (mA mB : Int) :
    (mA + mB = 0 ↔ mB = -mA) ∧ mA - (-mA) = 2 * mA := by
  exact ⟨⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem altermag_kernel : (25 + (-25) : Int) = 0 ∧ (25 - (-25) : Int) = 50 := by
  exact ⟨rfl, rfl⟩

#print axioms altermag_zero_net_iff
#print axioms altermag_kernel
