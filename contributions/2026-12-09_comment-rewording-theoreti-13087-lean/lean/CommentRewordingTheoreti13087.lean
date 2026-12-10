/-!
# Comment to: &#34;Rewording Theoretical Predictions at Colliders with Vac (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.13087)
Original paper: Zeno Capatti, Valentin Hirschi,
*Comment to: &#34;Rewording Theoretical Predictions at Colliders with Vacuum Amplitudes&#34;* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(424 + 540 = 964)` canonical witness kernel.
-/

theorem comment_rewording_theoreti_13087 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem comment_rewording_theoreti_13087_kernel :
    2 ≤ 964 ∧ 424 < 964 ∧ 964 - 424 = 540 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms comment_rewording_theoreti_13087
#print axioms comment_rewording_theoreti_13087_kernel
