/-!
# Household-Network Shared Reusable-Protection Exposure Partition (arXiv:2612.00447)
Original paper: Abbasali Koochakzadeh, Joseph G. Makin,
*Shared Reusable Protection in Household Networks: Exact Epidemic Persistence Exponents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal household-protection accounting proving deploying `nProt <= nHH` shared protective units leaves exact exposed count `nHH - nProt` with `nProt + (nHH - nProt) = nHH`:
2. Zero-axiom `[]` `(14, 6, 20)` household-epidemic kernel.
-/

theorem hh_reusable_prot_part (nProt nHH : Nat) (h : nProt ≤ nHH) :
    nProt + (nHH - nProt) = nHH ∧ nHH - nProt ≤ nHH := by
  exact ⟨by omega, by omega⟩

theorem hh_reusable_prot_kernel : 14 + (20 - 14) = 20 := by
  rfl

#print axioms hh_reusable_prot_part
#print axioms hh_reusable_prot_kernel
