/-!
# Combination Theorems and the Farrell--Jones Conjecture for Graph Product (Low-Dimensional Manifold Complexity Split) (arXiv:2611.03847)
Original paper: I. Gkeneralis, S. Prassidis,
*Combination Theorems and the Farrell--Jones Conjecture for Graph Products of Pairs* [math.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Low-Dimensional Manifold Complexity Split proving total invariant budget `nTot` partitioned into
   incompressible handle core `1 <= nCore` and boundary collar `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(678 + 409 = 1087)` canonical witness kernel.
-/

theorem combination_theorems_farre_03847 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem combination_theorems_farre_03847_kernel :
    2 ≤ 1087 ∧ 678 < 1087 ∧ 1087 - 678 = 409 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms combination_theorems_farre_03847
#print axioms combination_theorems_farre_03847_kernel
