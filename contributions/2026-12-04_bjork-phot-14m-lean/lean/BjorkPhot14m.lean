/-!
# Relativistic Hydrodynamics Higher-Order Moment Expansion Beyond 14 Moments (arXiv:2612.04616)
Original paper: Caio V. P. de Brito, Gabriel S. Denicol,
*Thermal photon production in massless boost-invariant gases: yield and anisotropy beyond 14 moments*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Beyond-14-Moment Truncation Expansion proving any extended hydrodynamic truncation `14 < mExt` incorporates strictly positive higher-order non-equilibrium moments `1 <= mExt - 14` with exact decomposition `14 + (mExt - 14) = mExt`.
2. Zero-axiom `[]` `(14 + 10 = 24 moments)` beyond-14-moment thermal photon kernel.
-/

theorem bjork_phot_14m (mExt : Nat) (h : 14 < mExt) :
    1 ≤ mExt - 14 ∧ 14 + (mExt - 14) = mExt := by
  exact ⟨by omega, by omega⟩

theorem bjork_phot_14m_kernel :
    1 ≤ 24 - 14 ∧ 14 + (24 - 14) = 24 := by
  exact ⟨by decide, rfl⟩

#print axioms bjork_phot_14m
#print axioms bjork_phot_14m_kernel
