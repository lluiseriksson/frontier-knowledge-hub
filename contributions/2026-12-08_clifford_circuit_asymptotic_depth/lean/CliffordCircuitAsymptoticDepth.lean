namespace CliffordCircuitAsymptoticDepth

/-- Parity XOR bitstep `x ^^^ y` modeling GF(2) CNOT target update. -/
def cnotTargetXor (ctrl tgt : Bool) : Bool := Bool.xor tgt ctrl

/-- CZ phase bit exponent `(x && y)` in `{0, 1}`. -/
def czPhaseBit (a b : Bool) : Bool := a && b

/-- CNOT stage schedule depth bound `sigma * lam + sigma * (c * c)`. -/
def stageDepthBound (sigma lam c : Nat) : Nat := sigma * lam + sigma * (c * c)

/-- Clifford group log2-phase-bit count `n * n + 2 * n`. -/
def pauliPhaseExp (n : Nat) : Nat := n * n + 2 * n

theorem cnot_target_involutive (ctrl tgt : Bool) :
    cnotTargetXor ctrl (cnotTargetXor ctrl tgt) = tgt := by
  cases ctrl <;> cases tgt <;> rfl

theorem cz_phase_symm (a b : Bool) :
    czPhaseBit a b = czPhaseBit b a := by
  cases a <;> cases b <;> rfl

theorem cz_self_inverse_mod2 (b : Bool) :
    Bool.xor b b = false := by
  cases b <;> rfl

theorem cnot_cz_conjugation_bit (x0 x1 x2 : Bool) :
    czPhaseBit (Bool.xor x1 x0) x2 = Bool.xor (czPhaseBit x0 x2) (czPhaseBit x1 x2) := by
  cases x0 <;> cases x1 <;> cases x2 <;> rfl

theorem stageDepthBound_factored (sigma lam c : Nat) :
    stageDepthBound sigma lam c = sigma * (lam + c * c) := by
  dsimp [stageDepthBound]
  exact (Nat.mul_add sigma lam (c * c)).symm

theorem stageDepthBound_lower_linear (sigma lam c : Nat) :
    sigma * lam <= stageDepthBound sigma lam c := by
  dsimp [stageDepthBound]
  exact Nat.le_add_right (sigma * lam) (sigma * (c * c))

theorem stageDepthBound_monotone_lam {sigma lam1 lam2 c : Nat} (h : lam1 <= lam2) :
    stageDepthBound sigma lam1 c <= stageDepthBound sigma lam2 c := by
  dsimp [stageDepthBound]
  exact Nat.add_le_add_right (Nat.mul_le_mul_left sigma h) (sigma * (c * c))

theorem basis_cover_ceil_pos {q m : Nat} (hq : 1 <= q) (hm : 1 <= m) :
    0 < (q + (m - 1)) / m := by
  have hden : 0 < m := hm
  have hnum : m <= q + (m - 1) := by
    have hq1 : 1 + (m - 1) <= q + (m - 1) := Nat.add_le_add_right hq (m - 1)
    rw [Nat.add_comm 1 (m - 1), Nat.sub_add_cancel hm] at hq1
    exact hq1
  exact Nat.div_pos hnum hden

theorem pauliPhaseExp_succ_gap (n : Nat) :
    pauliPhaseExp (n + 1) - pauliPhaseExp n = 2 * n + 3 := by
  dsimp [pauliPhaseExp]
  rw [Nat.add_mul (n) 1 (n + 1), Nat.mul_add n n 1, Nat.one_mul, Nat.mul_one]
  rw [Nat.mul_add 2 n 1]
  have hid : n * n + n + (n + 1) + (2 * n + 2 * 1) = (n * n + 2 * n) + (2 * n + 3) := by
    rw [Nat.mul_one]
    rw [Nat.add_assoc (n * n) n (n + 1), ← Nat.add_assoc n n 1, ← Nat.two_mul n]
    rw [Nat.add_assoc (n * n) (2 * n + 1) (2 * n + 2)]
    rw [Nat.add_assoc (2 * n) 1 (2 * n + 2), ← Nat.add_assoc 1 (2 * n) 2]
    rw [Nat.add_comm 1 (2 * n), Nat.add_assoc (2 * n) 1 2]
    rw [← Nat.add_assoc (n * n) (2 * n) (2 * n + (1 + 2))]
  rw [hid, Nat.add_comm (n * n + 2 * n) (2 * n + 3), Nat.add_sub_cancel]

theorem symp_four_pow_minus_one_pos (j : Nat) (hj : 1 <= j) :
    0 < 4 ^ j - 1 := by
  have hp : 4 <= 4 ^ j := by
    have he : 4 ^ 1 <= 4 ^ j := Nat.pow_le_pow_right (by decide : 0 < 4) hj
    exact he
  exact Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (by decide : 1 < 4) hp)

theorem clifford_order_c1 : 2 ^ (1 * 1 + 2 * 1) * (4 ^ 1 - 1) = 24 := by decide

theorem hadamard_order_two_sq : (2 : Nat) * 2 = 4 := rfl

theorem depth_canonical_stage_count : (3 : Nat) + 2 = 5 := rfl

theorem qubit_count_pos (n : Nat) (hn : 1 <= n) : 0 < n := hn

theorem cnot_gate_preserving_parity (a b : Bool) :
    Bool.xor (Bool.xor a b) b = a := by
  cases a <;> cases b <;> rfl

theorem symplectic_group_dim_double (n : Nat) : n + n = 2 * n :=
  (Nat.two_mul n).symm

theorem phase_group_card_four : (4 : Nat) = 2 * 2 := rfl

theorem pauli_factor_exponent_nonneg (n : Nat) : n <= pauliPhaseExp n := by
  dsimp [pauliPhaseExp]
  have h1 : n <= 2 * n := by
    rw [Nat.two_mul]
    exact Nat.le_add_left n n
  exact Nat.le_trans h1 (Nat.le_add_left (2 * n) (n * n))

theorem cz_symmetric_edges (u v : Int) : u * v = v * u := Int.mul_comm u v

theorem circuit_layer_step_pos (l : Nat) : 0 < l + 1 := Nat.succ_pos l

end CliffordCircuitAsymptoticDepth
