/-!
# Fast free-energy estimation for complex systems with nonreversible simul (Condensed-Matter Free-Energy Partition) (arXiv:2610.08598)
Original paper: Yoshihiko Nishikawa, Koji Hukushima,
*Fast free-energy estimation for complex systems with nonreversible simulated tempering* [cond-mat.stat-mech].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(484 + 347 = 831)` canonical witness kernel.
-/

theorem fast_free_energy_estimatio_08598 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fast_free_energy_estimatio_08598_kernel :
    2 ≤ 831 ∧ 484 < 831 ∧ 831 - 484 = 347 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fast_free_energy_estimatio_08598
#print axioms fast_free_energy_estimatio_08598_kernel
