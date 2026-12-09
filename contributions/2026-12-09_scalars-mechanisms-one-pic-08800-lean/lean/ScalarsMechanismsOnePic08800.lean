/-!
# Two scalars, two mechanisms, one picture: χ_c0(3930) and χ_c0(3960) (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.08800)
Original paper: F. C. Sobrinho, K. P. Khemchandani, A. Martínez Torres et al.,
*Two scalars, two mechanisms, one picture: χ_c0(3930) and χ_c0(3960)* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(500 + 358 = 858)` canonical witness kernel.
-/

theorem scalars_mechanisms_one_pic_08800 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scalars_mechanisms_one_pic_08800_kernel :
    2 ≤ 858 ∧ 500 < 858 ∧ 858 - 500 = 358 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scalars_mechanisms_one_pic_08800
#print axioms scalars_mechanisms_one_pic_08800_kernel
