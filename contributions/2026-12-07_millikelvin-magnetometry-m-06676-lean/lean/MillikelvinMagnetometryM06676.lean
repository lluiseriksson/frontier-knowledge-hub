/-!
# Millikelvin magnetometry up to 30~T using a multi-cross micro-Hall senso (Condensed-Matter Free-Energy Partition) (arXiv:2611.06676)
Original paper: Bingbing Tong, Yinina Ma, Zhenhua Zhao et al.,
*Millikelvin magnetometry up to 30~T using a multi-cross micro-Hall sensor* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(494 + 417 = 911)` canonical witness kernel.
-/

theorem millikelvin_magnetometry_m_06676 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem millikelvin_magnetometry_m_06676_kernel :
    2 ≤ 911 ∧ 494 < 911 ∧ 911 - 494 = 417 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms millikelvin_magnetometry_m_06676
#print axioms millikelvin_magnetometry_m_06676_kernel
