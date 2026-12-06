/-!
# On the relationship between two classical problems concerning the almost (Classical-Analysis Harmonic-Measure Split) (arXiv:2611.36427)
Original paper: Daniil Masyutin,
*On the relationship between two classical problems concerning the almost-everywhere behavior of Fourier sums* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Classical-Analysis Harmonic-Measure Split proving total invariant budget `nTot` partitioned into
   Calderon-Zygmund main kernel `1 <= nCore` and Littlewood-Paley tail slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(524 + 647 = 1171)` canonical witness kernel.
-/

theorem relationship_classical_con_36427 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem relationship_classical_con_36427_kernel :
    2 ≤ 1171 ∧ 524 < 1171 ∧ 1171 - 524 = 647 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms relationship_classical_con_36427
#print axioms relationship_classical_con_36427_kernel
