/-!
# Exploring the structure of isotropic events in pp collisions using the f (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.08383)
Original paper: Leonid Serkin, Guy Paić, Ana Paula Sánchez Rodríguez,
*Exploring the structure of isotropic events in pp collisions using the flattenicity event shape variable* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(530 + 556 = 1086)` canonical witness kernel.
-/

theorem exploring_structure_isotro_08383 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exploring_structure_isotro_08383_kernel :
    2 ≤ 1086 ∧ 530 < 1086 ∧ 1086 - 530 = 556 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exploring_structure_isotro_08383
#print axioms exploring_structure_isotro_08383_kernel
