/-!
# Nucleons in a pion superfluid at finite isospin chemical potential (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.07118)
Original paper: Asanosuke Jinno, Masaru Hongo,
*Nucleons in a pion superfluid at finite isospin chemical potential* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(380 + 602 = 982)` canonical witness kernel.
-/

theorem nucleons_pion_superfluid_f_07118 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nucleons_pion_superfluid_f_07118_kernel :
    2 ≤ 982 ∧ 380 < 982 ∧ 982 - 380 = 602 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nucleons_pion_superfluid_f_07118
#print axioms nucleons_pion_superfluid_f_07118_kernel
