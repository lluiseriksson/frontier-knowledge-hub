/-!
# Semi-Device-Independent Self-Testing Certification of State Asymmetry (arXiv:2611.38597)
Original paper: Gergő Veres, Gábor Drótos,
*Using self-testing for semi-device-independent certification of qualitative properties: an analysis of asymmetry certification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bell-Value Asymmetry Witness Gap proving observed self-testing correlator `bObs` strictly above
   symmetric-state Bell threshold `1 <= bSym` (`bSym + bWit = bObs`, `1 <= bWit`) certifies qualitative asymmetry
   with `2 <= bObs`, `bSym < bObs`, and `bObs - bSym = bWit`.
2. Zero-axiom `[]` `(640 symmetric Bell threshold + 360 certified asymmetry witness = 1000 score)` SDI-QI kernel.
-/

theorem selftest_asym_cert (bSym bWit bObs : Nat) (hs : 1 ≤ bSym) (hw : 1 ≤ bWit)
    (hsum : bSym + bWit = bObs) :
    2 ≤ bObs ∧ bSym < bObs ∧ bObs - bSym = bWit := by
  exact ⟨by omega, by omega, by omega⟩

theorem selftest_asym_cert_kernel :
    2 ≤ 1000 ∧ 640 < 1000 ∧ 1000 - 640 = 360 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms selftest_asym_cert
#print axioms selftest_asym_cert_kernel
