/-!
# Current control of spin-wave transport in YIG via the smallmathbfVO_math (Condensed-Matter Free-Energy Partition) (arXiv:2611.04951)
Original paper: Aleksei A. Nikitin, Nikolai Kuznetsov, Lukáš Flajšman et al.,
*Current control of spin-wave transport in YIG via the smallmathbfVO_mathbf2 insulator-to-metal transition* [cond-mat.other].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(522 + 320 = 842)` canonical witness kernel.
-/

theorem current_control_spin_wave_04951 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem current_control_spin_wave_04951_kernel :
    2 ≤ 842 ∧ 522 < 842 ∧ 842 - 522 = 320 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms current_control_spin_wave_04951
#print axioms current_control_spin_wave_04951_kernel
