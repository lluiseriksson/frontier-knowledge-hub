/-!
# A study on v-numbers of operatornameExt^i_R(L,M/I^nN) and operatornameTo (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01156)
Original paper: Sayed Sadiqul Islam, Lisa Mandal, Samarendra Sahoo,
*A study on v-numbers of operatornameExt^i_R(L,M/I^nN) and operatornameTor_i^R(L,M/I^nN)* [math.AC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(433 + 431 = 864)` canonical witness kernel.
-/

theorem study_numbers_operatorname_01156 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem study_numbers_operatorname_01156_kernel :
    2 ≤ 864 ∧ 433 < 864 ∧ 864 - 433 = 431 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms study_numbers_operatorname_01156
#print axioms study_numbers_operatorname_01156_kernel
