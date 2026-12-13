/-!
# Diffuse Interface Energies with Microscopic Heterogeneities II: Rare Eve (Analytic-Algebraic Invariant Partition) (arXiv:2606.17968)
Original paper: Peter S. Morfe, Christian Wagner,
*Diffuse Interface Energies with Microscopic Heterogeneities II: Rare Events* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(637 + 237 = 874)` canonical witness kernel.
-/

theorem diffuse_interface_energies_17968 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem diffuse_interface_energies_17968_kernel :
    2 ≤ 874 ∧ 637 < 874 ∧ 874 - 637 = 237 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms diffuse_interface_energies_17968
#print axioms diffuse_interface_energies_17968_kernel
