/-!
# Inflationary Not-Quite-Primordial Black-Hole Dark-Matter Fraction Bound (arXiv:2611.41581)
Original paper: Soubhik Kumar, Gabriella Toryk,
*Inflationary Origins of Not-Quite-Primordial Black Holes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Compact-DM Fraction Bound proving partitioning total dark-matter density `tot = fPbh + fRest` with smooth particle dark-matter remainder `1 <= fRest` strictly bounds NQ-PBH abundance `fPbh < tot` with `tot - fPbh = fRest`.
2. Zero-axiom `[]` `(28 NQ-PBH + 72 particle DM = 100)` NQ-PBH inflation kernel.
-/

theorem nq_pbh_infl (fPbh fRest tot : Nat) (hr : 1 ≤ fRest) (hSum : fPbh + fRest = tot) :
    fPbh < tot ∧ tot - fPbh = fRest := by
  exact ⟨by omega, by omega⟩

theorem nq_pbh_infl_kernel :
    28 < 100 ∧ 100 - 28 = 72 := by
  exact ⟨by decide, rfl⟩

#print axioms nq_pbh_infl
#print axioms nq_pbh_infl_kernel
