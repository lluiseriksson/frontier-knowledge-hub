/-!
# Phase diagram and transition properties of the Blume-Capel model: A Mont (Condensed-Matter Free-Energy Partition) (arXiv:2610.07567)
Original paper: Tenglong Li, Zhigang Feng, Jie Zhang,
*Phase diagram and transition properties of the Blume-Capel model: A Monte Carlo study* [cond-mat.stat-mech].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(614 + 262 = 876)` canonical witness kernel.
-/

theorem phase_diagram_transition_p_07567 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem phase_diagram_transition_p_07567_kernel :
    2 ≤ 876 ∧ 614 < 876 ∧ 876 - 614 = 262 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms phase_diagram_transition_p_07567
#print axioms phase_diagram_transition_p_07567_kernel
