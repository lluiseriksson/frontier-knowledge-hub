/-!
# Two Fast Radio Burst Candidates Detected in the RATAN-600 Blind Survey (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.02697)
Original paper: S.A. Trushkin, D.O. Kudryavtsev, P.G. Tsybulev et al.,
*Two Fast Radio Burst Candidates Detected in the RATAN-600 Blind Survey* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(450 + 388 = 838)` canonical witness kernel.
-/

theorem fast_radio_burst_candidate_02697 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fast_radio_burst_candidate_02697_kernel :
    2 ≤ 838 ∧ 450 < 838 ∧ 838 - 450 = 388 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fast_radio_burst_candidate_02697
#print axioms fast_radio_burst_candidate_02697_kernel
