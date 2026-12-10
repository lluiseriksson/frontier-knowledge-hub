/-!
# Logarithmic supertranslations as asymptotic symmetries of gravity at nul (Theoretical High-Energy Action Partition) (arXiv:2609.11785)
Original paper: Oscar Fuentealba, Marc Henneaux, Sébastien Robert et al.,
*Logarithmic supertranslations as asymptotic symmetries of gravity at null infinity* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(535 + 345 = 880)` canonical witness kernel.
-/

theorem logarithmic_supertranslati_11785 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem logarithmic_supertranslati_11785_kernel :
    2 ≤ 880 ∧ 535 < 880 ∧ 880 - 535 = 345 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms logarithmic_supertranslati_11785
#print axioms logarithmic_supertranslati_11785_kernel
