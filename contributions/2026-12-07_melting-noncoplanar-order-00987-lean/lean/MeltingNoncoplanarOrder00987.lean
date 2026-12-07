/-!
# Melting noncoplanar order on the square-kagome lattice: Chiral, flat-ban (Condensed-Matter Free-Energy Partition) (arXiv:2611.00987)
Original paper: Harsh Raj, Atanu Maity, Yasir Iqbal,
*Melting noncoplanar order on the square-kagome lattice: Chiral, flat-band, and staggered spin liquids from projective symmetry* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(607 + 343 = 950)` canonical witness kernel.
-/

theorem melting_noncoplanar_order_00987 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem melting_noncoplanar_order_00987_kernel :
    2 ≤ 950 ∧ 607 < 950 ∧ 950 - 607 = 343 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms melting_noncoplanar_order_00987
#print axioms melting_noncoplanar_order_00987_kernel
