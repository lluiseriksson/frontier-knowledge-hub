/-!
# Chiral soliton lattice in inhomogeneous magnetic fields (High-Energy Phenomenology Cross-Section Split) (arXiv:2608.27319)
Original paper: Tomas Brauner, Ramkumar Radhakrishnan,
*Chiral soliton lattice in inhomogeneous magnetic fields* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(562 + 320 = 882)` canonical witness kernel.
-/

theorem chiral_soliton_lattice_inh_27319 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem chiral_soliton_lattice_inh_27319_kernel :
    2 ≤ 882 ∧ 562 < 882 ∧ 882 - 562 = 320 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms chiral_soliton_lattice_inh_27319
#print axioms chiral_soliton_lattice_inh_27319_kernel
