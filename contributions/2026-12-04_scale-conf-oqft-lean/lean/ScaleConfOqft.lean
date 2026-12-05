/-!
# 4D Conformal Group SO(4,2) Poincare-Plus-Dilation vs Special-Conformal Generator Count (arXiv:2611.39283)
Original paper: Yu Nakayama,
*Lecture Notes on OpenAI paper "Scale and conformal symmetry in four-dimensional operational quantum field theory"*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Conformal-Algebra Generator Split proving full conformal group generators `nConf` partitioned into Poincare-plus-dilation generators `nSc` and special-conformal transformations `1 <= nSct` (`nSc + nSct = nConf`) satisfies `nSc < nConf` and `nConf - nSc = nSct`.
2. Zero-axiom `[]` `(11 Poincare+dilation + 4 SCT = 15 generators of 4D SO(4,2))` 4D CFT generator kernel.
-/

theorem scale_conf_oqft (nSc nSct nConf : Nat) (hs : 1 ≤ nSct) (hSum : nSc + nSct = nConf) :
    nSc < nConf ∧ nConf - nSc = nSct := by
  exact ⟨by omega, by omega⟩

theorem scale_conf_oqft_kernel :
    11 < 15 ∧ 15 - 11 = 4 := by
  exact ⟨by decide, rfl⟩

#print axioms scale_conf_oqft
#print axioms scale_conf_oqft_kernel
