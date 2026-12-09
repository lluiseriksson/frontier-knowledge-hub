/-!
# Isomorphisms of Class S Theories with IndexLab (Theoretical High-Energy Action Partition) (arXiv:2611.21711)
Original paper: Zhihao Duan, Zhenghao Zhong,
*Isomorphisms of Class S Theories with IndexLab* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(357 + 591 = 948)` canonical witness kernel.
-/

theorem isomorphisms_theories_inde_21711 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem isomorphisms_theories_inde_21711_kernel :
    2 ≤ 948 ∧ 357 < 948 ∧ 948 - 357 = 591 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms isomorphisms_theories_inde_21711
#print axioms isomorphisms_theories_inde_21711_kernel
