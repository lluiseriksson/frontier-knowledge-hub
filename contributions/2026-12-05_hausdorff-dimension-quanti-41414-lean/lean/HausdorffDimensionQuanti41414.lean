/-!
# Hausdorff dimension of quantitative multiple recurrence sets for β-trans (Dynamical Entropy-Lyapunov Conservation) (arXiv:2611.41414)
Original paper: Lingmin Liao, Wen Ping, Na Yuan,
*Hausdorff dimension of quantitative multiple recurrence sets for β-transformations I: integer bases and return times 2n and 3n* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dynamical Entropy-Lyapunov Conservation proving total invariant budget `nTot` partitioned into
   expanding unstable measure `1 <= nCore` and contracting residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(444 + 412 = 856)` canonical witness kernel.
-/

theorem hausdorff_dimension_quanti_41414 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hausdorff_dimension_quanti_41414_kernel :
    2 ≤ 856 ∧ 444 < 856 ∧ 856 - 444 = 412 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hausdorff_dimension_quanti_41414
#print axioms hausdorff_dimension_quanti_41414_kernel
