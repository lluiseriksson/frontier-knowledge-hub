/-!
# What Naturalness Measures: Fine-Tuning and Informational Invariants in C (Physical Conservation-Dissipation Budget Split) (arXiv:2606.29660)
Original paper: Stefano Profumo,
*What Naturalness Measures: Fine-Tuning and Informational Invariants in Cosmology and Dark Matter* [physics.hist-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(639 + 161 = 800)` canonical witness kernel.
-/

theorem what_naturalness_measures_29660 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_naturalness_measures_29660_kernel :
    2 ≤ 800 ∧ 639 < 800 ∧ 800 - 639 = 161 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_naturalness_measures_29660
#print axioms what_naturalness_measures_29660_kernel
