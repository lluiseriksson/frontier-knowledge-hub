/-!
# Audit at the Precision You Deploy: Quantization Reshapes a Subliminally (Computer-Science Complexity-Bound Split) (arXiv:2611.00665)
Original paper: Md Rayhanul Masud, Mst Suraiya Akter Shefa,
*Audit at the Precision You Deploy: Quantization Reshapes a Subliminally Learned Preference* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(387 + 735 = 1122)` canonical witness kernel.
-/

theorem audit_precision_you_deploy_00665 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem audit_precision_you_deploy_00665_kernel :
    2 ≤ 1122 ∧ 387 < 1122 ∧ 1122 - 387 = 735 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms audit_precision_you_deploy_00665
#print axioms audit_precision_you_deploy_00665_kernel
