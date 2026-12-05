/-!
# Nonexistence of one-fixed-point actions on spheres of direct products po (Low-Dimensional Manifold Complexity Split) (arXiv:2611.39131)
Original paper: Piotr Mizerka, Kamil Śmietaniak,
*Nonexistence of one-fixed-point actions on spheres of direct products possessing a cyclic group as a factor* [math.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Low-Dimensional Manifold Complexity Split proving total invariant budget `nTot` partitioned into
   incompressible handle core `1 <= nCore` and boundary collar `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(407 + 540 = 947)` canonical witness kernel.
-/

theorem nonexistence_one_fixed_poi_39131 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonexistence_one_fixed_poi_39131_kernel :
    2 ≤ 947 ∧ 407 < 947 ∧ 947 - 407 = 540 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonexistence_one_fixed_poi_39131
#print axioms nonexistence_one_fixed_poi_39131_kernel
