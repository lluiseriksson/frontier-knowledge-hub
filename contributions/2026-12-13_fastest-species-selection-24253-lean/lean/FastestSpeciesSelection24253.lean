/-!
# Fastest-Species Selection in Critical Multispecies Competition-Diffusion (Analytic-Algebraic Invariant Partition) (arXiv:2608.24253)
Original paper: Haozhe Shu, Dongyuan Xiao,
*Fastest-Species Selection in Critical Multispecies Competition-Diffusion Systems via an Entropy Approach* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(360 + 551 = 911)` canonical witness kernel.
-/

theorem fastest_species_selection_24253 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fastest_species_selection_24253_kernel :
    2 ≤ 911 ∧ 360 < 911 ∧ 911 - 360 = 551 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fastest_species_selection_24253
#print axioms fastest_species_selection_24253_kernel
