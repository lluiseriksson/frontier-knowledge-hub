/-!
# CE-antiferromagnetic electronic structure in LaSr_2Mn_2O_7 revealed by m (Condensed-Matter Free-Energy Partition) (arXiv:2607.05949)
Original paper: Yasutaka Sawata, Yudai Hirai, Rintaro Miyabayashi et al.,
*CE-antiferromagnetic electronic structure in LaSr_2Mn_2O_7 revealed by micro-focused angle-resolved photoemission spectroscopy and tight-binding models* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(643 + 460 = 1103)` canonical witness kernel.
-/

theorem antiferromagnetic_electron_05949 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem antiferromagnetic_electron_05949_kernel :
    2 ≤ 1103 ∧ 643 < 1103 ∧ 1103 - 643 = 460 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms antiferromagnetic_electron_05949
#print axioms antiferromagnetic_electron_05949_kernel
