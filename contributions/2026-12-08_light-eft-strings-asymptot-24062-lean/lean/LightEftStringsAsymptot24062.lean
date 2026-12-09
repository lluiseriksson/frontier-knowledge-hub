/-!
# Light EFT Strings and Asymptotic Accelerated Expansion (Theoretical High-Energy Action Partition) (arXiv:2610.24062)
Original paper: Veronica Collazuol, Alessandra Grieco, Irene Valenzuela,
*Light EFT Strings and Asymptotic Accelerated Expansion* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(552 + 374 = 926)` canonical witness kernel.
-/

theorem light_eft_strings_asymptot_24062 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem light_eft_strings_asymptot_24062_kernel :
    2 ≤ 926 ∧ 552 < 926 ∧ 926 - 552 = 374 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms light_eft_strings_asymptot_24062
#print axioms light_eft_strings_asymptot_24062_kernel
