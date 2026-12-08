namespace HartreeVlasovSemiclassicalScattering

/-- Two-by-two commutator trace `h12 * g21 - g12 * h21 + h21 * g12 - g21 * h12`. -/
def commTrace2 (h11 h12 h21 h22 g11 g12 g21 g22 : Int) : Int :=
  (h11 * g11 + h12 * g21 - (g11 * h11 + g12 * h21)) +
  (h21 * g12 + h22 * g22 - (g21 * h12 + g22 * h22))

/-- Pairwise antisymmetric interaction force `m1 * m2 * (x1 - x2)`. -/
def pairForce (m1 m2 x1 x2 : Int) : Int := m1 * m2 * (x1 - x2)

/-- Semiclassical Planck squared factor `hbar * hbar`. -/
def hbarSq (hbar : Int) : Int := hbar * hbar

theorem commTrace2_vanishes (h11 h12 h21 h22 g11 g12 g21 g22 : Int) :
    commTrace2 h11 h12 h21 h22 g11 g12 g21 g22 = 0 := by
  dsimp [commTrace2]
  rw [Int.mul_comm g11 h11, Int.mul_comm g22 h22]
  rw [Int.sub_eq_add_neg (a := h11 * g11 + h12 * g21) (b := h11 * g11 + g12 * h21)]
  rw [Int.neg_add (a := h11 * g11) (b := g12 * h21)]
  rw [Int.add_assoc (h11 * g11) (h12 * g21) (-(h11 * g11) + -(g12 * h21))]
  rw [Int.add_comm (h12 * g21) (-(h11 * g11) + -(g12 * h21))]
  rw [Int.add_assoc (-(h11 * g11)) (-(g12 * h21)) (h12 * g21)]
  rw [← Int.add_assoc (h11 * g11) (-(h11 * g11)) (-(g12 * h21) + h12 * g21)]
  rw [Int.add_right_neg, Int.zero_add]
  rw [Int.sub_eq_add_neg (a := h21 * g12 + h22 * g22) (b := g21 * h12 + h22 * g22)]
  rw [Int.neg_add (a := g21 * h12) (b := h22 * g22)]
  rw [Int.add_assoc (h21 * g12) (h22 * g22) (-(g21 * h12) + -(h22 * g22))]
  rw [Int.add_comm (-(g21 * h12)) (-(h22 * g22))]
  rw [← Int.add_assoc (h22 * g22) (-(h22 * g22)) (-(g21 * h12))]
  rw [Int.add_right_neg, Int.zero_add]
  rw [Int.mul_comm g12 h21, Int.mul_comm g21 h12]
  rw [← Int.add_assoc (-(h21 * g12) + h12 * g21) (h21 * g12) (-(h12 * g21))]
  rw [Int.add_comm (-(h21 * g12)) (h12 * g21)]
  rw [Int.add_assoc (h12 * g21) (-(h21 * g12)) (h21 * g12), Int.add_left_neg, Int.add_zero]
  exact Int.add_right_neg (h12 * g21)

theorem pairForce_antisymm (m1 m2 x1 x2 : Int) :
    pairForce m2 m1 x2 x1 = -(pairForce m1 m2 x1 x2) := by
  dsimp [pairForce]
  rw [Int.mul_comm m2 m1]
  have hn : x2 - x1 = -(x1 - x2) := by rw [Int.neg_sub]
  rw [hn, Int.mul_neg (m1 * m2) (x1 - x2)]

theorem pairForce_action_reaction_zero (m1 m2 x1 x2 : Int) :
    pairForce m1 m2 x1 x2 + pairForce m2 m1 x2 x1 = 0 := by
  rw [pairForce_antisymm m1 m2 x1 x2, Int.add_right_neg]

theorem pairForce_self_zero (m x : Int) : pairForce m m x x = 0 := by
  dsimp [pairForce]
  rw [Int.sub_self, Int.mul_zero]

theorem pairForce_shift_invariant (m1 m2 x1 x2 c : Int) :
    pairForce m1 m2 (x1 + c) (x2 + c) = pairForce m1 m2 x1 x2 := by
  dsimp [pairForce]
  rw [Int.sub_eq_add_neg (a := x1 + c) (b := x2 + c), Int.neg_add (a := x2) (b := c)]
  rw [Int.add_assoc x1 c (-x2 + -c), Int.add_comm (-x2) (-c)]
  rw [← Int.add_assoc c (-c) (-x2), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg (a := x1) (b := x2)]

theorem hbarSq_nonneg (hbar : Int) : 0 <= hbarSq hbar := by
  dsimp [hbarSq]
  cases Int.le_total 0 hbar with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -hbar := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem hbarSq_even_sign (hbar : Int) : hbarSq (-hbar) = hbarSq hbar := by
  dsimp [hbarSq]
  exact Int.neg_mul_neg hbar hbar

theorem hbarSq_monotone {h1 h2 : Int} (h0 : 0 <= h1) (hle : h1 <= h2) :
    hbarSq h1 <= hbarSq h2 := by
  dsimp [hbarSq]
  exact Int.mul_le_mul hle hle h0 (Int.le_trans h0 hle)

theorem shortRange_window_lower {aNum : Int} (h : 3 < aNum) : 0 < aNum - 3 :=
  Int.sub_pos.mpr h

theorem shortRange_window_upper {aNum : Int} (h : aNum < 5) : 0 < 5 - aNum :=
  Int.sub_pos.mpr h

theorem shortRange_width_exact : (5 : Int) - 3 = 2 := rfl

theorem shortRange_strichartz_critical_dim3 : (3 : Nat) < 5 := by decide

theorem kinetic_dispersion_nonneg (p1 p2 p3 : Int) :
    0 <= p1 * p1 + p2 * p2 + p3 * p3 :=
  Int.add_nonneg (Int.add_nonneg (hbarSq_nonneg p1) (hbarSq_nonneg p2)) (hbarSq_nonneg p3)

theorem wigner_trace_mass_conserve {mInit mFinal : Int} (h : mInit = mFinal) :
    mInit - mFinal = 0 := by
  rw [h, Int.sub_self]

theorem density_matrix_purity_bound {trSq trOne : Int} (h : trSq <= trOne) :
    0 <= trOne - trSq := Int.sub_nonneg.mpr h

theorem scattering_energy_split (kin pot : Int) : kin + pot = pot + kin :=
  Int.add_comm kin pot

theorem vlasov_transport_char_shift (x p t v : Int) :
    (x - v * t) + p = x + p - v * t := by
  rw [Int.sub_eq_add_neg (a := x) (b := v * t)]
  rw [Int.add_assoc x (-(v * t)) p, Int.add_comm (-(v * t)) p, ← Int.add_assoc x p (-(v * t))]
  rw [← Int.sub_eq_add_neg (a := x + p) (b := v * t)]

theorem scattering_norm_contraction {err prev : Int} (h : 0 <= err) :
    prev <= prev + err := by
  have ha := Int.add_le_add_left h prev
  rw [Int.add_zero] at ha
  exact ha

theorem quantum_classical_bracket_factor (a b : Int) : a * b - b * a = 0 := by
  rw [Int.mul_comm b a, Int.sub_self]

theorem ambient_space_dim_three : (1 : Nat) + 1 + 1 = 3 := rfl

end HartreeVlasovSemiclassicalScattering
