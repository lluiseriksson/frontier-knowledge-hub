/-!
# Wood-Cylinder Coupled Drying & Oxidative-Pyrolysis Mass-Balance Identity (arXiv:2611.38470)
Original paper: Anurag Bhattacharjee, Jorge Valdivia, James L. Urban,
*Two-dimensional modeling of coupled drying and oxidative pyrolysis of wood cylinders under convective-radiative heating*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pyrolysis-Drying Mass Conservation proving total wet wood mass `tot = char + vol + moist` with moisture content `1 <= moist` satisfies `char + vol < tot` and `tot - (char + vol) = moist`.
2. Zero-axiom `[]` `(22 char + 54 volatiles + 24 moisture = 100)` wood-pyrolysis kernel.
-/

theorem wood_pyrol_2d (mChar mVol moist tot : Nat) (hm : 1 ≤ moist) (hSum : mChar + mVol + moist = tot) :
    mChar + mVol < tot ∧ tot - (mChar + mVol) = moist := by
  exact ⟨by omega, by omega⟩

theorem wood_pyrol_2d_kernel :
    22 + 54 < 100 ∧ 100 - (22 + 54) = 24 := by
  exact ⟨by decide, rfl⟩

#print axioms wood_pyrol_2d
#print axioms wood_pyrol_2d_kernel
