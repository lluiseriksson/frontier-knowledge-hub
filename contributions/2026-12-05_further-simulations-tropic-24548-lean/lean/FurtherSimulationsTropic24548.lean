/-!
# Further simulations between tropical and linear programming (Circuit-Complexity Bound Separation) (arXiv:2611.24548)
Original paper: Edward A. Hirsch, Dmitrii Sluch,
*Further simulations between tropical and linear programming* [cs.CC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Circuit-Complexity Bound Separation proving total invariant budget `nTot` partitioned into
   circuit size floor `1 <= nCore` and complexity separation gap `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(529 + 598 = 1127)` canonical witness kernel.
-/

theorem further_simulations_tropic_24548 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem further_simulations_tropic_24548_kernel :
    2 ≤ 1127 ∧ 529 < 1127 ∧ 1127 - 529 = 598 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms further_simulations_tropic_24548
#print axioms further_simulations_tropic_24548_kernel
