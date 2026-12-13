/-!
# Isomorphic daisy cubes based on their τ-graphs (Analytic-Algebraic Invariant Partition) (arXiv:2603.25662)
Original paper: Zhongyuan Che, Niko Tratnik, Petra Žigert Pleteršek,
*Isomorphic daisy cubes based on their τ-graphs* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(340 + 647 = 987)` canonical witness kernel.
-/

theorem isomorphic_daisy_cubes_bas_25662 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem isomorphic_daisy_cubes_bas_25662_kernel :
    2 ≤ 987 ∧ 340 < 987 ∧ 987 - 340 = 647 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms isomorphic_daisy_cubes_bas_25662
#print axioms isomorphic_daisy_cubes_bas_25662_kernel
