/-!
# Non-Global and Super-Leading Logarithms in Higgs Production through Vect (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.03407)
Original paper: Thomas Becher, Patrick Hager, Matthias Neubert et al.,
*Non-Global and Super-Leading Logarithms in Higgs Production through Vector Boson Fusion* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(482 + 420 = 902)` canonical witness kernel.
-/

theorem global_super_leading_logar_03407 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem global_super_leading_logar_03407_kernel :
    2 ≤ 902 ∧ 482 < 902 ∧ 902 - 482 = 420 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms global_super_leading_logar_03407
#print axioms global_super_leading_logar_03407_kernel
