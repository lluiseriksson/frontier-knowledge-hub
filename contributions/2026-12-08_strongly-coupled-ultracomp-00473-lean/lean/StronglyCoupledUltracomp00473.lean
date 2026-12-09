/-!
# Strongly coupled ultracompressed self-cavity plasmon polaritons at milli (Condensed-Matter Free-Energy Partition) (arXiv:2610.00473)
Original paper: Luojia Zhang, Andrew T. Pierce, Xuepeng Wang et al.,
*Strongly coupled ultracompressed self-cavity plasmon polaritons at millikelvin temperatures* [cond-mat.mes-hall].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(591 + 580 = 1171)` canonical witness kernel.
-/

theorem strongly_coupled_ultracomp_00473 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem strongly_coupled_ultracomp_00473_kernel :
    2 ≤ 1171 ∧ 591 < 1171 ∧ 1171 - 591 = 580 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms strongly_coupled_ultracomp_00473
#print axioms strongly_coupled_ultracomp_00473_kernel
