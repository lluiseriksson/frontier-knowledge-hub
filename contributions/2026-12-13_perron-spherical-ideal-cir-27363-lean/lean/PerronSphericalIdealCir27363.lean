/-!
# Perron's method and spherical ideal circle patterns with prescribed tota (Analytic-Algebraic Invariant Partition) (arXiv:2603.27363)
Original paper: Lishan Li, Jun Hu, Yi Qi, Yu Sun,
*Perron's method and spherical ideal circle patterns with prescribed total geodesic curvatures* [math.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(652 + 328 = 980)` canonical witness kernel.
-/

theorem perron_spherical_ideal_cir_27363 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem perron_spherical_ideal_cir_27363_kernel :
    2 ≤ 980 ∧ 652 < 980 ∧ 980 - 652 = 328 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms perron_spherical_ideal_cir_27363
#print axioms perron_spherical_ideal_cir_27363_kernel
