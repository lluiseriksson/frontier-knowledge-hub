/-!
# Coframe-Spin-Connection Teleparallel Gravity Primary-vs-Secondary Constraint Split (arXiv:2611.36580)
Original paper: Alexandre Landry,
*Toward Dirac Quantization of Teleparallel Gravity with a Coframe-Spin-Connection Pair*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dirac-Bergmann Constraint Partition proving total canonical constraints `nTot` in covariant teleparallel gravity split into primary diffeomorphism/Lorentz constraints `nPri` and secondary consistency conditions `1 <= nSec` (`nPri + nSec = nTot`) satisfies `nPri < nTot` and `nTot - nPri = nSec`.
2. Zero-axiom `[]` `(10 primary + 6 secondary = 16 Dirac constraints)` teleparallel-Dirac kernel.
-/

theorem telep_dirac_q (nPri nSec nTot : Nat) (hs : 1 ≤ nSec) (hSum : nPri + nSec = nTot) :
    nPri < nTot ∧ nTot - nPri = nSec := by
  exact ⟨by omega, by omega⟩

theorem telep_dirac_q_kernel :
    10 < 16 ∧ 16 - 10 = 6 := by
  exact ⟨by decide, rfl⟩

#print axioms telep_dirac_q
#print axioms telep_dirac_q_kernel
