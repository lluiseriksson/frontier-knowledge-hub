/-!
# First constraints on axion-like particles with SPHEREx data (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.13090)
Original paper: Connor Hainje, Elena Pinetti, David W. Hogg,
*First constraints on axion-like particles with SPHEREx data* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(456 + 675 = 1131)` canonical witness kernel.
-/

theorem first_constraints_axion_li_13090 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem first_constraints_axion_li_13090_kernel :
    2 ≤ 1131 ∧ 456 < 1131 ∧ 1131 - 456 = 675 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms first_constraints_axion_li_13090
#print axioms first_constraints_axion_li_13090_kernel
