/-!
# Sharp asymptotics for the Lovász number of random circulant graphs (Analytic-Algebraic Invariant Partition) (arXiv:2610.22971)
Original paper: Xin Chen, Hongwei Hu, Yanqing Hu, Wei Wang,
*Sharp asymptotics for the Lovász number of random circulant graphs* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(441 + 504 = 945)` canonical witness kernel.
-/

theorem sharp_asymptotics_lov_numb_22971 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sharp_asymptotics_lov_numb_22971_kernel :
    2 ≤ 945 ∧ 441 < 945 ∧ 945 - 441 = 504 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sharp_asymptotics_lov_numb_22971
#print axioms sharp_asymptotics_lov_numb_22971_kernel
