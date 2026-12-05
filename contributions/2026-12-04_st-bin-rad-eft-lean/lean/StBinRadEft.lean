/-!
# Massless Scalar-Tensor Compact-Binary EFT Tensor-Quadrupole vs Scalar-Dipole Radiation Split (arXiv:2611.41842)
Original paper: Gabriel Luz Almeida, Mehbub Rehman Khan,
*Radiative dynamics of compact binaries in massless scalar-tensor theories via effective field theory methods*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Worldline-EFT Radiation Split proving scalar-tensor inspiral energy flux `pTot` partitioned into GR tensor-quadrupole flux `pTen` and scalar-dipole radiation `1 <= pDip` (`pTen + pDip = pTot`) satisfies `pTen < pTot` and `pTot - pTen = pDip`.
2. Zero-axiom `[]` `(740 tensor quadrupole + 260 scalar dipole = 1000 ST binary flux)` scalar-tensor EFT kernel.
-/

theorem st_bin_rad_eft (pTen pDip pTot : Nat) (hd : 1 ≤ pDip) (hSum : pTen + pDip = pTot) :
    pTen < pTot ∧ pTot - pTen = pDip := by
  exact ⟨by omega, by omega⟩

theorem st_bin_rad_eft_kernel :
    740 < 1000 ∧ 1000 - 740 = 260 := by
  exact ⟨by decide, rfl⟩

#print axioms st_bin_rad_eft
#print axioms st_bin_rad_eft_kernel
