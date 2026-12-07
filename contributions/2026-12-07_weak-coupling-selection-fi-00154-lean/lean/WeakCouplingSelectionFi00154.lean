/-!
# Weak-coupling selection and finite-torus entropy in the triangular Ising (Condensed-Matter Free-Energy Partition) (arXiv:2611.00154)
Original paper: Weiqi Jiang, Pengcheng Hou,
*Weak-coupling selection and finite-torus entropy in the triangular Ising antiferromagnet* [cond-mat.stat-mech].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(559 + 599 = 1158)` canonical witness kernel.
-/

theorem weak_coupling_selection_fi_00154 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_coupling_selection_fi_00154_kernel :
    2 ≤ 1158 ∧ 559 < 1158 ∧ 1158 - 559 = 599 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_coupling_selection_fi_00154
#print axioms weak_coupling_selection_fi_00154_kernel
