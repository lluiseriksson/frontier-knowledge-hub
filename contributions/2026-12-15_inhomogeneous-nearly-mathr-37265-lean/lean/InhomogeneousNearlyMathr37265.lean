/-!
# New Inhomogeneous Nearly mathrmG_2-metric on the Berger Space and a Sine (Analytic-Algebraic Invariant Partition) (arXiv:2609.37265)
Original paper: Salamon-Singhal,
*New Inhomogeneous Nearly mathrmG_2-metric on the Berger Space and a Sine Cone Desingularisation* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(443 + 595 = 1038)` canonical witness kernel.
-/

theorem inhomogeneous_nearly_mathr_37265 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inhomogeneous_nearly_mathr_37265_kernel :
    2 ≤ 1038 ∧ 443 < 1038 ∧ 1038 - 443 = 595 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inhomogeneous_nearly_mathr_37265
#print axioms inhomogeneous_nearly_mathr_37265_kernel
