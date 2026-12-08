namespace SiliconSpinValleyInitError

/-- Relative valley phase difference `phi2 - phi1`. -/
def relValleyPhase (phi1 phi2 : Int) : Int := phi2 - phi1

/-- Total valley-coupled square magnitude `tIntra^2 + tInter^2`. -/
def totalTunnelSq (tIntra tInter : Int) : Int := tIntra * tIntra + tInter * tInter

/-- Diagonal valley splitting sum invariant around `eps`. -/
def hamiltonianTrace5 (eps e1 e2 e3 e4 : Int) : Int := eps + e1 + e2 + e3 + e4

theorem relValleyPhase_antisymm (phi1 phi2 : Int) :
    relValleyPhase phi1 phi2 = -(relValleyPhase phi2 phi1) := by
  dsimp [relValleyPhase]
  rw [Int.neg_sub]

theorem relValleyPhase_zero_aligned (phi : Int) : relValleyPhase phi phi = 0 := by
  dsimp [relValleyPhase]
  exact Int.sub_self phi

theorem relValleyPhase_shift_invariant (phi1 phi2 c : Int) :
    relValleyPhase (phi1 + c) (phi2 + c) = relValleyPhase phi1 phi2 := by
  dsimp [relValleyPhase]
  rw [Int.sub_eq_add_neg (a := phi2 + c) (b := phi1 + c), Int.neg_add (a := phi1) (b := c)]
  rw [Int.add_assoc phi2 c (-phi1 + -c), Int.add_comm (-phi1) (-c)]
  rw [← Int.add_assoc c (-c) (-phi1), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg (a := phi2) (b := phi1)]

theorem totalTunnelSq_comm (tIntra tInter : Int) :
    totalTunnelSq tIntra tInter = totalTunnelSq tInter tIntra := by
  dsimp [totalTunnelSq]
  exact Int.add_comm (tIntra * tIntra) (tInter * tInter)

theorem totalTunnelSq_nonneg (tIntra tInter : Int) : 0 <= totalTunnelSq tIntra tInter := by
  dsimp [totalTunnelSq]
  have h1 : 0 <= tIntra * tIntra := by
    cases Int.le_total 0 tIntra with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -tIntra := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  have h2 : 0 <= tInter * tInter := by
    cases Int.le_total 0 tInter with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -tInter := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg h1 h2

theorem totalTunnelSq_zero_inter (tc : Int) :
    totalTunnelSq tc 0 = tc * tc := by
  dsimp [totalTunnelSq]
  rw [Int.add_zero]

theorem totalTunnelSq_zero_intra (tc : Int) :
    totalTunnelSq 0 tc = tc * tc := by
  dsimp [totalTunnelSq]
  rw [Int.zero_add]

theorem totalTunnelSq_parity_flip (tIntra tInter : Int) :
    totalTunnelSq (-tIntra) (-tInter) = totalTunnelSq tIntra tInter := by
  dsimp [totalTunnelSq]
  rw [Int.neg_mul_neg tIntra tIntra, Int.neg_mul_neg tInter tInter]

theorem bright_coupling_double_sq (tIntra tInter : Int) :
    2 * (tIntra * tIntra) + 2 * (tInter * tInter) = 2 * totalTunnelSq tIntra tInter := by
  dsimp [totalTunnelSq]
  rw [← Int.mul_add 2 (tIntra * tIntra) (tInter * tInter)]

theorem bright_coupling_four_modes (tIntra tInter : Int) :
    2 * (2 * (tIntra * tIntra)) + 2 * (2 * (tInter * tInter)) = 4 * totalTunnelSq tIntra tInter := by
  rw [← Int.mul_assoc 2 2 (tIntra * tIntra), ← Int.mul_assoc 2 2 (tInter * tInter)]
  have h4 : (2 : Int) * 2 = 4 := rfl
  rw [h4]
  dsimp [totalTunnelSq]
  rw [← Int.mul_add 4 (tIntra * tIntra) (tInter * tInter)]

theorem singlet_trace_balanced (eps ev1 ev2 : Int) :
    hamiltonianTrace5 eps (ev2 - ev1) (-(ev1 + ev2)) (ev1 + ev2) (ev1 - ev2) = eps := by
  dsimp [hamiltonianTrace5]
  rw [Int.add_assoc (eps + (ev2 - ev1)) (-(ev1 + ev2)) (ev1 + ev2), Int.add_left_neg, Int.add_zero]
  rw [Int.add_assoc eps (ev2 - ev1) (ev1 - ev2)]
  have hzero : (ev2 - ev1) + (ev1 - ev2) = 0 := by
    rw [Int.sub_eq_add_neg (a := ev2) (b := ev1), Int.sub_eq_add_neg (a := ev1) (b := ev2)]
    rw [Int.add_assoc ev2 (-ev1) (ev1 + -ev2), ← Int.add_assoc (-ev1) ev1 (-ev2)]
    rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]
  rw [hzero, Int.add_zero]

theorem dark_state_anti_cancel (a : Int) : a * 1 + a * (-1) = 0 := by
  rw [Int.mul_one, Int.mul_neg a 1, Int.mul_one, Int.add_right_neg]

theorem dark_state_orthogonal : (1 : Int) * 0 + 0 * 1 = 0 := rfl

theorem valley_gap_symmetric_bound {ev1 ev2 : Int} (h : ev1 = ev2) :
    ev2 - ev1 = 0 := by
  rw [h, Int.sub_self]

theorem valley_detuning_gap_nonneg {eps1 eps2 : Int} (h : eps1 <= eps2) :
    0 <= eps2 - eps1 := Int.sub_nonneg.mpr h

theorem qubit_hilbert_dim_five : (1 : Nat) + 4 = 5 := rfl

theorem dark_subspace_dim_split : (2 : Nat) + 3 = 5 := rfl

theorem initialized_fidelity_ceiling {err : Int} (h : 0 <= err) : 1 - err <= 1 := by
  have h1 := Int.sub_le_sub_left h 1
  rw [Int.sub_zero] at h1
  exact h1

theorem fidelity_complement_nonneg {f : Int} (h : f <= 1) : 0 <= 1 - f :=
  Int.sub_nonneg.mpr h

theorem valley_phase_period_shift (p k : Int) : p + k - k = p := by
  rw [Int.sub_eq_add_neg (a := p + k) (b := k), Int.add_assoc p k (-k), Int.add_right_neg, Int.add_zero]

end SiliconSpinValleyInitError
