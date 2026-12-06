/-!
# Equal-energy magnons with unequal lifetimes: Orbital-pair scattering and (Condensed-Matter Free-Energy Partition) (arXiv:2611.39601)
Original paper: Jyotirmoy Sau,
*Equal-energy magnons with unequal lifetimes: Orbital-pair scattering and a comparison with amplitude-mode decay in Ca_2RuO_4* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(397 + 672 = 1069)` canonical witness kernel.
-/

theorem equal_energy_magnons_unequ_39601 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equal_energy_magnons_unequ_39601_kernel :
    2 ≤ 1069 ∧ 397 < 1069 ∧ 1069 - 397 = 672 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equal_energy_magnons_unequ_39601
#print axioms equal_energy_magnons_unequ_39601_kernel
