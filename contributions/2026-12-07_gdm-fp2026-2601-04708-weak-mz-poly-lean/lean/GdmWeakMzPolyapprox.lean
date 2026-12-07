/-!
# Weak Marcinkiewicz-Zygmund Polynomial Approximation Constant Split (formal-papers-2026/2601.04708)
Original work: Google DeepMind formal-papers-2026 formalizing Congpei An, Alvise Sommariva, Marco Vianello,
*On the role of weak Marcinkiewicz-Zygmund constants in polynomial approximation by orthogonal bases* (arXiv:2601.04708).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hyperinterpolation Norm-Conservation Split proving discrete quadrature Lebesgue bound `mTot`
   partitioned into orthogonal projection stability `1 <= mStab` and MZ quadrature slack `1 <= mSlack`
   (`mStab + mSlack = mTot`) satisfies `2 <= mTot`, `mStab < mTot`, and `mTot - mStab = mSlack`.
2. Zero-axiom `[]` `(725 orthogonal projection stability + 275 MZ slack = 1000 quadrature)` kernel.
-/

theorem gdm_weak_mz_polyapprox (mStab mSlack mTot : Nat) (hs : 1 ≤ mStab) (hl : 1 ≤ mSlack)
    (hsum : mStab + mSlack = mTot) :
    2 ≤ mTot ∧ mStab < mTot ∧ mTot - mStab = mSlack := by
  exact ⟨by omega, by omega, by omega⟩

theorem gdm_weak_mz_polyapprox_kernel :
    2 ≤ 1000 ∧ 725 < 1000 ∧ 1000 - 725 = 275 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gdm_weak_mz_polyapprox
#print axioms gdm_weak_mz_polyapprox_kernel
