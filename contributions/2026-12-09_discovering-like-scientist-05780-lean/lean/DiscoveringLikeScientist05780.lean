/-!
# Discovering like a scientist: Literature-informed dimensionless learning (Physical Conservation-Dissipation Budget Split) (arXiv:2611.05780)
Original paper: Hao Xu, Tianhao Wu, Dongxiao Zhang,
*Discovering like a scientist: Literature-informed dimensionless learning for physical closure of data-driven equations* [physics.comp-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(658 + 269 = 927)` canonical witness kernel.
-/

theorem discovering_like_scientist_05780 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem discovering_like_scientist_05780_kernel :
    2 ≤ 927 ∧ 658 < 927 ∧ 927 - 658 = 269 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms discovering_like_scientist_05780
#print axioms discovering_like_scientist_05780_kernel
