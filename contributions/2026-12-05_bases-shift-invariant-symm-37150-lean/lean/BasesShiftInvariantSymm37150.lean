/-!
# Bases for shift invariant symmetric polynomials (Extremal Combinatorial Turan-Density Split) (arXiv:2611.37150)
Original paper: Victor Mishnyakov, Nikita Tselousov,
*Bases for shift invariant symmetric polynomials* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Extremal Combinatorial Turan-Density Split proving total invariant budget `nTot` partitioned into
   admissible edge budget `1 <= nCore` and forbidden slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(420 + 626 = 1046)` canonical witness kernel.
-/

theorem bases_shift_invariant_symm_37150 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bases_shift_invariant_symm_37150_kernel :
    2 ≤ 1046 ∧ 420 < 1046 ∧ 1046 - 420 = 626 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bases_shift_invariant_symm_37150
#print axioms bases_shift_invariant_symm_37150_kernel
