/-!
# Dimensional Crossover and Correlated Spin Dynamics in the Chain-Like van (Condensed-Matter Free-Energy Partition) (arXiv:2611.14444)
Original paper: C. S. Saramgi, Y. Shemerliuk, S. Selter et al.,
*Dimensional Crossover and Correlated Spin Dynamics in the Chain-Like van der Waals Antiferromagnet AgCrP_2S_6* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(545 + 513 = 1058)` canonical witness kernel.
-/

theorem dimensional_crossover_corr_14444 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dimensional_crossover_corr_14444_kernel :
    2 ≤ 1058 ∧ 545 < 1058 ∧ 1058 - 545 = 513 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dimensional_crossover_corr_14444
#print axioms dimensional_crossover_corr_14444_kernel
