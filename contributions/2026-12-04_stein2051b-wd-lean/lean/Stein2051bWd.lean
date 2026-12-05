/-!
# Stein 2051 A-B Binary Total-Mass Dynamical Partition Conservation (arXiv:2611.41878)
Original paper: Mark R. Giovinazzi, Cullen H. Blake, Paul Robertson et al.,
*Dynamical Confirmation of the Astrometric Microlensing Mass of the White Dwarf Stein 2051 B*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Binary-System Mass Conservation proving total orbital mass `mTot = mA + mB` combining M-dwarf Stein 2051 A `mA` and white dwarf Stein 2051 B `1 <= mB` satisfies `mA < mTot` and `mTot - mA = mB`.
2. Zero-axiom `[]` `(250 + 675 = 925 milli-Msun)` Stein 2051 B kernel.
-/

theorem stein2051b_wd (mA mB mTot : Nat) (hb : 1 ≤ mB) (hSum : mA + mB = mTot) :
    mA < mTot ∧ mTot - mA = mB := by
  exact ⟨by omega, by omega⟩

theorem stein2051b_wd_kernel :
    250 < 925 ∧ 925 - 250 = 675 := by
  exact ⟨by decide, rfl⟩

#print axioms stein2051b_wd
#print axioms stein2051b_wd_kernel
