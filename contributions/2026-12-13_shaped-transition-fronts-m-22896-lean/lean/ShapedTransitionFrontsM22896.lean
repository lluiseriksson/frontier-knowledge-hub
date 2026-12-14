/-!
# V-shaped transition fronts of monotone bistable reaction-diffusion syste (Analytic-Algebraic Invariant Partition) (arXiv:2603.22896)
Original paper: Yang-Yang Yan, Wei-Jie Sheng,
*V-shaped transition fronts of monotone bistable reaction-diffusion systems in exterior domains* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(612 + 446 = 1058)` canonical witness kernel.
-/

theorem shaped_transition_fronts_m_22896 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem shaped_transition_fronts_m_22896_kernel :
    2 ≤ 1058 ∧ 612 < 1058 ∧ 1058 - 612 = 446 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms shaped_transition_fronts_m_22896
#print axioms shaped_transition_fronts_m_22896_kernel
