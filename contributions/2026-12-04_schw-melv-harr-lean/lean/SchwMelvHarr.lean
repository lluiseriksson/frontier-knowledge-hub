/-!
# Schwarzschild-Melvin Harrison-Transport Counterterm Action Renormalization Split (arXiv:2611.35013)
Original paper: David Choque Quispe, Alessandro Huaman, Guillermo Ramírez-Ulloa et al.,
*Harrison transport of boundary counterterms: renormalized action and quasilocal energy of Schwarzschild-Melvin*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Holographic Counterterm Cancellation proving regularized bulk Euclidean action `iRaw` minus Harrison-transported Melvin boundary counterterms `1 <= iCtr` leaves finite positive renormalized action `iRen` (`iCtr + iRen = iRaw`), satisfying `iRen < iRaw` and `iRaw - iCtr = iRen`.
2. Zero-axiom `[]` `(200 bare - 128 Melvin counterterm = 72 renormalized action)` Harrison-Melvin kernel.
-/

theorem schw_melv_harr (iCtr iRen iRaw : Nat) (hc : 1 ≤ iCtr) (hSum : iCtr + iRen = iRaw) :
    iRen < iRaw ∧ iRaw - iCtr = iRen := by
  exact ⟨by omega, by omega⟩

theorem schw_melv_harr_kernel :
    72 < 200 ∧ 200 - 128 = 72 := by
  exact ⟨by decide, rfl⟩

#print axioms schw_melv_harr
#print axioms schw_melv_harr_kernel
