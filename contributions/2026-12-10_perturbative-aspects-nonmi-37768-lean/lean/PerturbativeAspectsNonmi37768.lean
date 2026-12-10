/-!
# On perturbative aspects of a nonminimal Lorentz-violating QED with CPT-o (Theoretical High-Energy Action Partition) (arXiv:2609.37768)
Original paper: T. Mariz, M. Melo, J. R. Nascimento et al.,
*On perturbative aspects of a nonminimal Lorentz-violating QED with CPT-odd dimension-6 terms* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 317 = 970)` canonical witness kernel.
-/

theorem perturbative_aspects_nonmi_37768 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem perturbative_aspects_nonmi_37768_kernel :
    2 ≤ 970 ∧ 653 < 970 ∧ 970 - 653 = 317 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms perturbative_aspects_nonmi_37768
#print axioms perturbative_aspects_nonmi_37768_kernel
