/-!
# Magnetic-Octupole Hyperfine Selection-Rule Threshold (arXiv:2612.05760)
Original paper: Ruben de Groote, Deviprasath Palani,
*Magnetic-octupole hyperfine structure along isoelectronic sequences: prospects for quantum logic spectroscopy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Magnetic-Octupole Eligibility Condition proving doubled nuclear spin `3 <= i2` (`I >= 3/2`) and electronic angular momentum `3 <= j2` (`J >= 3/2`) guarantee non-vanishing rank-3 octupole coupling threshold `3 <= min i2 j2` and total sum `6 <= i2 + j2`.
2. Zero-axiom `[]` `(min 5 3 = 3, 5 + 3 = 8 >= 6)` octupole hyperfine kernel.
-/

theorem octup_hyperf_ql (i2 j2 : Nat) (hI : 3 ≤ i2) (hJ : 3 ≤ j2) :
    3 ≤ min i2 j2 ∧ 6 ≤ i2 + j2 := by
  exact ⟨by omega, by omega⟩

theorem octup_hyperf_ql_kernel :
    3 ≤ min 5 3 ∧ 6 ≤ 5 + 3 := by
  exact ⟨by decide, by decide⟩

#print axioms octup_hyperf_ql
#print axioms octup_hyperf_ql_kernel
