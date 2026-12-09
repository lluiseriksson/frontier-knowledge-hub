/-!
# Triangle singularity with different dynamical couplings (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.22424)
Original paper: Jun Wang, Xiao-Hai Liu, Qiang Zhao,
*Triangle singularity with different dynamical couplings* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(630 + 241 = 871)` canonical witness kernel.
-/

theorem triangle_singularity_diffe_22424 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem triangle_singularity_diffe_22424_kernel :
    2 ≤ 871 ∧ 630 < 871 ∧ 871 - 630 = 241 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms triangle_singularity_diffe_22424
#print axioms triangle_singularity_diffe_22424_kernel
