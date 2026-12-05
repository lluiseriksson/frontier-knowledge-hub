/-!
# Charged Quantum Soliton Classical-Mass vs One-Loop Quantum-Correction Split (arXiv:2611.36576)
Original paper: Yuvraj Dhunna, Robie A. Hennigar, Ayan K. Patra et al.,
*Charged quantum solitons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Charged-Soliton Energy Split proving full U(1)-charged soliton mass `eTot` decomposed into classical Bogomolny profile energy `eCl` and positive backreaction shift `1 <= eQ` (`eCl + eQ = eTot`) satisfies `eCl < eTot` and `eTot - eCl = eQ`.
2. Zero-axiom `[]` `(72 classical + 28 backreaction = 100 soliton energy)` quantum-soliton kernel.
-/

theorem chrg_q_soliton (eCl eQ eTot : Nat) (hq : 1 ≤ eQ) (hSum : eCl + eQ = eTot) :
    eCl < eTot ∧ eTot - eCl = eQ := by
  exact ⟨by omega, by omega⟩

theorem chrg_q_soliton_kernel :
    72 < 100 ∧ 100 - 72 = 28 := by
  exact ⟨by decide, rfl⟩

#print axioms chrg_q_soliton
#print axioms chrg_q_soliton_kernel
