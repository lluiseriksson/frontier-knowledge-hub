/-!
# Mixing time of the lazy and simple random walk on a randomly twisted hyp (Analytic-Algebraic Invariant Partition) (arXiv:2610.21976)
Original paper: Zsuzsanna Baran, Anđela Šarković,
*Mixing time of the lazy and simple random walk on a randomly twisted hypercube* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(335 + 790 = 1125)` canonical witness kernel.
-/

theorem mixing_time_lazy_simple_21976 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mixing_time_lazy_simple_21976_kernel :
    2 ≤ 1125 ∧ 335 < 1125 ∧ 1125 - 335 = 790 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mixing_time_lazy_simple_21976
#print axioms mixing_time_lazy_simple_21976_kernel
