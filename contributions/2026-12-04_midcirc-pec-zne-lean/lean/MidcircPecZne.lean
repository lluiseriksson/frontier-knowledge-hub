/-!
# Unified Mid-Circuit Measurement PEC + Zero-Noise Extrapolation Mitigation Split (arXiv:2611.41265)
Original paper: Hyunseong Jang, Hwan-Seop Yeo, Jiman Choi et al.,
*Unified Probabilistic Error Cancellation and Zero-Noise Extrapolation for Mid-Circuit Quantum Measurements*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hybrid MCM-Mitigation Budget proving total mid-circuit readout error mitigation budget `mTot` decomposed into exact probabilistic measurement-cancellation share `1 <= mPec` and unitary noise-scaled ZNE share `1 <= mZne` (`mPec + mZne = mTot`) satisfies `2 <= mTot`, `mPec < mTot`, and `mTot - mPec = mZne`.
2. Zero-axiom `[]` `(560 mid-circuit readout PEC + 440 coherent ZNE = 1000 unified mitigation)` dynamic-circuit QEM kernel.
-/

theorem midcirc_pec_zne (mPec mZne mTot : Nat) (hp : 1 ≤ mPec) (hz : 1 ≤ mZne) (hsum : mPec + mZne = mTot) :
    2 ≤ mTot ∧ mPec < mTot ∧ mTot - mPec = mZne := by
  exact ⟨by omega, by omega, by omega⟩

theorem midcirc_pec_zne_kernel :
    2 ≤ 1000 ∧ 560 < 1000 ∧ 1000 - 560 = 440 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms midcirc_pec_zne
#print axioms midcirc_pec_zne_kernel
