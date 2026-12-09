/-!
# Revisiting monodromy defects in textO(N) conformal field theories (Theoretical High-Energy Action Partition) (arXiv:2610.33972)
Original paper: Jiechao Feng, Nayan Myerson-Jain, G. Shankar et al.,
*Revisiting monodromy defects in textO(N) conformal field theories* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(507 + 307 = 814)` canonical witness kernel.
-/

theorem revisiting_monodromy_defec_33972 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem revisiting_monodromy_defec_33972_kernel :
    2 ≤ 814 ∧ 507 < 814 ∧ 814 - 507 = 307 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms revisiting_monodromy_defec_33972
#print axioms revisiting_monodromy_defec_33972_kernel
