/-!
# Jet-Quenching Energy-Energy Correlator Three-Scale Angular Hierarchy (arXiv:2612.05846)
Original paper: Wen-Jing Xing, Shanshan Cao, Guang-You Qin,
*Energy-energy correlator as a probe of the vacuum-to-medium transition and parton mass scales in jet quenching*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EEC Angular-Scale Ordering proving dead-cone angle `rDead`, medium coherence angle `rMed`, and jet radius `rJet` satisfying `rDead < rMed < rJet` yield strict span `rDead < rJet` and additive angular zones `(rMed - rDead) + (rJet - rMed) = rJet - rDead`.
2. Zero-axiom `[]` `((35 - 12) + (80 - 35) = 68)` jet-quenching EEC kernel.
-/

theorem eec_jet_quench (rDead rMed rJet : Nat) (h1 : rDead < rMed) (h2 : rMed < rJet) :
    rDead < rJet ∧ (rMed - rDead) + (rJet - rMed) = rJet - rDead := by
  exact ⟨by omega, by omega⟩

theorem eec_jet_quench_kernel :
    12 < 80 ∧ (35 - 12) + (80 - 35) = 80 - 12 := by
  exact ⟨by decide, rfl⟩

#print axioms eec_jet_quench
#print axioms eec_jet_quench_kernel
