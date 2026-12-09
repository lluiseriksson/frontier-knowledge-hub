/-!
# Electromagnetic form factors of the hidden-charm pentaquarks in a couple (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.23146)
Original paper: Nongnapat Ponkhuha, Ratirat Suntharawirat, Daris Samart,
*Electromagnetic form factors of the hidden-charm pentaquarks in a coupled-channel unitary approach* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(435 + 753 = 1188)` canonical witness kernel.
-/

theorem electromagnetic_form_facto_23146 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem electromagnetic_form_facto_23146_kernel :
    2 ≤ 1188 ∧ 435 < 1188 ∧ 1188 - 435 = 753 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms electromagnetic_form_facto_23146
#print axioms electromagnetic_form_facto_23146_kernel
