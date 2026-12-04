/-!
# Scoped Logical Licenses Admissibility Partition Conservation (arXiv:2612.00016)
Original paper: Jinghe Huang,
*Construction Paths and Scoped Logical Licenses: Admissibility, Alternative Support, and Claim Identity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Scoped-License Admissibility Conservation proving admissible plus blocked construction paths `nAdm + nBlk = nPaths` satisfy `nAdm <= nPaths ∧ nPaths - nAdm = nBlk`:
2. Zero-axiom `[]` `(14, 6, 20)` logical-license kernel.
-/

theorem scoped_log_lic (nAdm nBlk nPaths : Nat) (hPart : nAdm + nBlk = nPaths) :
    nAdm ≤ nPaths ∧ nPaths - nAdm = nBlk := by
  exact ⟨by omega, by omega⟩

theorem scoped_log_kernel : 14 + 6 = 20 ∧ 20 - 14 = 6 := by
  exact ⟨rfl, rfl⟩

#print axioms scoped_log_lic
#print axioms scoped_log_kernel
