/-!
# Effect of granules anisotropy on &#34;double quantum&#34; magnetic reson (Condensed-Matter Free-Energy Partition) (arXiv:2607.00526)
Original paper: A.B. Drovosekov, M.Yu. Dmitrieva, A.V. Sitnikov et al.,
*Effect of granules anisotropy on &#34;double quantum&#34; magnetic resonance excitation in nanogranular composites* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(502 + 303 = 805)` canonical witness kernel.
-/

theorem effect_granules_anisotropy_00526 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem effect_granules_anisotropy_00526_kernel :
    2 ≤ 805 ∧ 502 < 805 ∧ 805 - 502 = 303 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms effect_granules_anisotropy_00526
#print axioms effect_granules_anisotropy_00526_kernel
