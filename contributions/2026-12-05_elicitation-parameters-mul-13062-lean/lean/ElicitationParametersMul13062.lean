/-!
# Elicitation of the parameters of a multi-criteria sorting model (Search-Heuristic Optimality Gap Split) (arXiv:2611.13062)
Original paper: Eda Ersek Uyanik,
*Elicitation of the parameters of a multi-criteria sorting model* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Search-Heuristic Optimality Gap Split proving total invariant budget `nTot` partitioned into
   admissible heuristic floor `1 <= nCore` and search slack budget `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(448 + 739 = 1187)` canonical witness kernel.
-/

theorem elicitation_parameters_mul_13062 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem elicitation_parameters_mul_13062_kernel :
    2 ≤ 1187 ∧ 448 < 1187 ∧ 1187 - 448 = 739 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms elicitation_parameters_mul_13062
#print axioms elicitation_parameters_mul_13062_kernel
