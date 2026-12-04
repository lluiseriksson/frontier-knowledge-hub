/-
Wave RV Item 2 — arXiv:2612.01244 [eess.IV]
Original paper: Antonis Paschalis, Panagiotis Chatziantoniou, Dimitris Theodoropoulos,
  Antonis Tsigkanos, Nektarios Kranitis,
  "High-Performance Hardware Accelerators for Next Generation On-Board Data Processing"
Our constructive formalization: exact orbital downlink feasibility criterion linking raw
hyperspectral sensor rate, observation duration, compression ratio, and contact downlink
capacity, proving monotonicity in compression ratio.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem downlink_feasible_monotone_cr (rRaw tObs rDl tDl d n1 n2 : Nat)
    (hfeas : rRaw * tObs * d ≤ rDl * tDl * n1) (hcr : n1 ≤ n2) :
    rRaw * tObs * d ≤ rDl * tDl * n2 := by
  have h1 : rDl * tDl * n1 ≤ rDl * tDl * n2 := Nat.mul_le_mul_left (rDl * tDl) hcr
  omega

theorem compression_reduces_storage (rawBits cr : Nat) (_hcr : 1 ≤ cr) :
    rawBits / cr ≤ rawBits := by
  exact Nat.div_le_self rawBits cr

#print axioms downlink_feasible_monotone_cr
#print axioms compression_reduces_storage

theorem onboard_hyperspec_kernel : 20 * 600 * 1 ≤ 2 * 1200 * 5 ∧ 12000 / 5 = 2400 := ⟨by decide, rfl⟩
#print axioms onboard_hyperspec_kernel
