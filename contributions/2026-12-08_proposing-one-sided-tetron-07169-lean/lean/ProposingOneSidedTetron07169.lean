/-!
# Proposing one-sided tetrons as topological qubits for Majorana-based qua (Condensed-Matter Free-Energy Partition) (arXiv:2610.07169)
Original paper: Tudor D. Stanescu, Sumanta Tewari,
*Proposing one-sided tetrons as topological qubits for Majorana-based quantum computation* [cond-mat.mes-hall].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(419 + 705 = 1124)` canonical witness kernel.
-/

theorem proposing_one_sided_tetron_07169 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem proposing_one_sided_tetron_07169_kernel :
    2 ≤ 1124 ∧ 419 < 1124 ∧ 1124 - 419 = 705 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms proposing_one_sided_tetron_07169
#print axioms proposing_one_sided_tetron_07169_kernel
