/-!
# M51 Transient Ultraluminous X-Ray Source Super-Eddington Luminosity Excess (arXiv:2611.37866)
Original paper: Anastasiya Yilmaz, Debora Lančová, Felix Fürst et al.,
*Discovery of a New Transient X-ray Source in M51 Detected in the Ultraluminous Regime*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Super-Eddington Outburst Excess proving a ULX transient luminosity `lUlx` strictly exceeding the stellar-mass Eddington limit `1 <= lEdd` (`lEdd < lUlx`) radiates super-Eddington excess `1 ≤ lUlx - lEdd`, `lUlx - lEdd < lUlx`, and `(lUlx - lEdd) + lEdd = lUlx`.
2. Zero-axiom `[]` `(45 ULX - 10 Eddington = 35 super-Eddington excess)` M51 ULX kernel.
-/

theorem m51_ulx_tran (lUlx lEdd : Nat) (he : 1 ≤ lEdd) (hlt : lEdd < lUlx) :
    1 ≤ lUlx - lEdd ∧ lUlx - lEdd < lUlx ∧ (lUlx - lEdd) + lEdd = lUlx := by
  exact ⟨by omega, by omega, by omega⟩

theorem m51_ulx_tran_kernel :
    1 ≤ 45 - 10 ∧ 45 - 10 < 45 ∧ (45 - 10) + 10 = 45 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms m51_ulx_tran
#print axioms m51_ulx_tran_kernel
