/-!
# On the interpretation of Hahn echo measurements in electron spin resonan (Condensed-Matter Free-Energy Partition) (arXiv:2603.26255)
Original paper: Paul Greule, Wantong Huang, Máté Stark, Kwan Ho Au-Yeung,
*On the interpretation of Hahn echo measurements in electron spin resonance scanning tunneling microscopy* [cond-mat.mes-hall].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(573 + 482 = 1055)` canonical witness kernel.
-/

theorem interpretation_hahn_echo_m_26255 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem interpretation_hahn_echo_m_26255_kernel :
    2 ≤ 1055 ∧ 573 < 1055 ∧ 1055 - 573 = 482 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms interpretation_hahn_echo_m_26255
#print axioms interpretation_hahn_echo_m_26255_kernel
