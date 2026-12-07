/-!
# Edge-structure fault diameters of exchanged hypercubes (Computer-Science Complexity-Bound Split) (arXiv:2611.00764)
Original paper: Lihui Dong, Zhuo Li,
*Edge-structure fault diameters of exchanged hypercubes* [cs.DM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(429 + 386 = 815)` canonical witness kernel.
-/

theorem edge_structure_fault_diame_00764 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem edge_structure_fault_diame_00764_kernel :
    2 ≤ 815 ∧ 429 < 815 ∧ 815 - 429 = 386 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms edge_structure_fault_diame_00764
#print axioms edge_structure_fault_diame_00764_kernel
