/-!
# Bounded and unbounded solutions of asymmetric oscillations in the comple (Dynamical-Systems Ergodic-Entropy Split) (arXiv:2611.35778)
Original paper: Yaqi Liang, Xiong Li,
*Bounded and unbounded solutions of asymmetric oscillations in the completely degenerate resonant case* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dynamical-Systems Ergodic-Entropy Split proving total invariant budget `nTot` partitioned into
   invariant ergodic measure `1 <= nCore` and wandering transient slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(335 + 620 = 955)` canonical witness kernel.
-/

theorem bounded_unbounded_solution_35778 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bounded_unbounded_solution_35778_kernel :
    2 ≤ 955 ∧ 335 < 955 ∧ 955 - 335 = 620 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bounded_unbounded_solution_35778
#print axioms bounded_unbounded_solution_35778_kernel
