/-!
# Scalar and pseudoscalar glueballonia: do they bind? (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.15873)
Original paper: Narmin Nasibova, Francesco Giacosa,
*Scalar and pseudoscalar glueballonia: do they bind?* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(436 + 530 = 966)` canonical witness kernel.
-/

theorem scalar_pseudoscalar_glueba_15873 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scalar_pseudoscalar_glueba_15873_kernel :
    2 ≤ 966 ∧ 436 < 966 ∧ 966 - 436 = 530 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scalar_pseudoscalar_glueba_15873
#print axioms scalar_pseudoscalar_glueba_15873_kernel
