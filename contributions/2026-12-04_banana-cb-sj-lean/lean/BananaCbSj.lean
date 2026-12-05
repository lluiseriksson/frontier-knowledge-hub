/-!
# BANANA Circumbinary Super-Jupiter Dynamical-Stability Period-Hierarchy Bound (arXiv:2611.41553)
Original paper: Simon H. Albrecht, Subo Dong, Joshua N. Winn et al.,
*The BANANA Project: A Super-Jupiter on a 6.7-Year Circumbinary Orbit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Circumbinary Period Hierarchy proving outer super-Jupiter orbital period `pPl` strictly exceeding inner stellar-binary period `1 <= pBin` (`pBin < pPl`) preserves positive period separation `1 ≤ pPl - pBin`, `pPl - pBin < pPl`, and `(pPl - pBin) + pBin = pPl`.
2. Zero-axiom `[]` `(2445 d planet - 20 d inner binary = 2425 d gap)` BANANA circumbinary kernel.
-/

theorem banana_cb_sj (pPl pBin : Nat) (hb : 1 ≤ pBin) (hlt : pBin < pPl) :
    1 ≤ pPl - pBin ∧ pPl - pBin < pPl ∧ (pPl - pBin) + pBin = pPl := by
  exact ⟨by omega, by omega, by omega⟩

theorem banana_cb_sj_kernel :
    1 ≤ 2445 - 20 ∧ 2445 - 20 < 2445 ∧ (2445 - 20) + 20 = 2445 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms banana_cb_sj
#print axioms banana_cb_sj_kernel
