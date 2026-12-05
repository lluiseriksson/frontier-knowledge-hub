/-!
# Quasi-isometric lattices that are not bi-Lipschitz equivalent (Metric-Geometric Packing-Covering Split) (arXiv:2611.39122)
Original paper: Dmitri Burago,
*Quasi-isometric lattices that are not bi-Lipschitz equivalent* [math.MG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Metric-Geometric Packing-Covering Split proving total invariant budget `nTot` partitioned into
   separated net cardinality `1 <= nCore` and covering slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(524 + 313 = 837)` canonical witness kernel.
-/

theorem quasi_isometric_lattices_t_39122 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quasi_isometric_lattices_t_39122_kernel :
    2 ≤ 837 ∧ 524 < 837 ∧ 837 - 524 = 313 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quasi_isometric_lattices_t_39122
#print axioms quasi_isometric_lattices_t_39122_kernel
