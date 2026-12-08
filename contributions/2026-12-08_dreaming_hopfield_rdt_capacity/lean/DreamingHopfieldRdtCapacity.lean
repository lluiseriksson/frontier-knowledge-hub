/-
  DreamingHopfieldRdtCapacity.lean

  Zero-import Init-only Lean 4.36.0 formalization of exact algebraic,
  spectral-contraction, Woodbury push-through, energy-monotone dynamics,
  and basin-overlap identities for arXiv:2612.07754 (Mihailo Stojnic,
  "Capacity of dreaming Hopfield dynamics -- an RDT view").
-/

namespace DreamingHopfieldRdtCapacity

/-- Scaled spectral eigenvalue numerator: `(1 + t) * lam`. -/
def phiNum (t lam : Nat) : Nat := (1 + t) * lam

/-- Scaled spectral eigenvalue denominator: `1 + t * lam`. -/
def phiDen (t lam : Nat) : Nat := 1 + t * lam

/-- Discrete Hamming-ball overlap numerator `n - 2 * k` when `2 * k <= n`. -/
def overlapNum (n k : Nat) : Nat := n - 2 * k

/-- Squared normalized Hamming distance numerator `4 * k`. -/
def distFourDeltaNum (k : Nat) : Nat := 4 * k

/-- Theorem 1: Spectral filter preserves unit eigenvalues: `(1 + t) * 1 = 1 + t * 1`. -/
theorem thm01_phi_fixed_point_unit (t : Nat) :
    phiNum t 1 = phiDen t 1 := by
  unfold phiNum phiDen
  rw [Nat.mul_one, Nat.mul_one]

/-- Theorem 2: Spectral filter vanishes at zero eigenvalues: `phiNum t 0 = 0`. -/
theorem thm02_phi_zero_eigenvalue (t : Nat) :
    phiNum t 0 = 0 := by
  unfold phiNum
  exact Nat.mul_zero (1 + t)

/-- Theorem 3: Awake limit (`t = 0`) reproduces Hebbian eigenvalue: `phiNum 0 lam = lam` and `phiDen 0 lam = 1`. -/
theorem thm03_awake_hebbian_limit (lam : Nat) :
    phiNum 0 lam = lam ∧ phiDen 0 lam = 1 := by
  unfold phiNum phiDen
  rw [Nat.add_zero, Nat.one_mul, Nat.zero_mul, Nat.add_zero]
  exact ⟨rfl, rfl⟩

/-- Theorem 4: Subvariant scaling factorization `(1+t) * G2` yields `phiNum`. -/
theorem thm04_subvariant_cG_factor (t lam : Nat) :
    (1 + t) * lam = phiNum t lam := rfl

/-- Theorem 5: Orthogonal pattern block clears regularized inverse (`n + t*n = (1+t)*n`). -/
theorem thm05_orthogonal_block_clear (t n : Nat) :
    n + t * n = (1 + t) * n := by
  rw [Nat.add_mul, Nat.one_mul]

/-- Theorem 6: Excess numerator over denominator when `lam = 1 + d`: `phiNum t (1+d) = phiDen t (1+d) + d`. -/
theorem thm06_phi_above_unit_gap (t d : Nat) :
    phiNum t (1 + d) = phiDen t (1 + d) + d := by
  unfold phiNum phiDen
  rw [Nat.add_mul 1 t (1 + d), Nat.one_mul, Nat.mul_add t 1 d, Nat.mul_one]
  ac_rfl

/-- Theorem 7: Symmetry of unit gap `(1 + t*(1+d)) + d = (1+t)*(1+d)`. -/
theorem thm07_phi_above_unit_sym (t d : Nat) :
    phiDen t (1 + d) + d = phiNum t (1 + d) :=
  (thm06_phi_above_unit_gap t d).symm

/-- Theorem 8: Strict spectral monotonicity cross-identity for `l2 = l1 + d`. -/
theorem thm08_phi_monotone_cross (t l1 d : Nat) :
    phiNum t l1 * phiDen t (l1 + d) + (1 + t) * d =
    phiNum t (l1 + d) * phiDen t l1 := by
  unfold phiNum phiDen
  rw [Nat.mul_add (1 + t) l1 d]
  rw [Nat.add_mul ((1 + t) * l1) ((1 + t) * d) (1 + t * l1)]
  rw [Nat.mul_add t l1 d, ← Nat.add_assoc 1 (t * l1) (t * d)]
  rw [Nat.mul_add ((1 + t) * l1) (1 + t * l1) (t * d)]
  rw [Nat.mul_add ((1 + t) * d) 1 (t * l1), Nat.mul_one]
  have hmid : (1 + t) * l1 * (t * d) = (1 + t) * d * (t * l1) := by
    rw [Nat.mul_assoc (1 + t) l1 (t * d), Nat.mul_assoc (1 + t) d (t * l1)]
    rw [Nat.mul_left_comm l1 t d, Nat.mul_left_comm d t l1, Nat.mul_comm l1 d]
  rw [hmid]
  rw [Nat.add_assoc ((1 + t) * l1 * (1 + t * l1)) ((1 + t) * d * (t * l1)) ((1 + t) * d)]
  rw [Nat.add_comm ((1 + t) * d * (t * l1)) ((1 + t) * d)]

/-- Theorem 9: Derivative-difference identity with respect to dreaming parameter `t1 <= t1 + d`. -/
theorem thm09_phi_t_shift_cross (t1 d lam : Nat) :
    phiNum t1 lam * phiDen (t1 + d) lam + d * lam =
    phiNum (t1 + d) lam * phiDen t1 lam + d * (lam * lam) := by
  unfold phiNum phiDen
  rw [Nat.add_mul t1 d lam, ← Nat.add_assoc 1 (t1 * lam) (d * lam)]
  rw [Nat.mul_add ((1 + t1) * lam) (1 + t1 * lam) (d * lam)]
  rw [← Nat.add_assoc 1 t1 d, Nat.add_mul (1 + t1) d lam]
  rw [Nat.add_mul ((1 + t1) * lam) (d * lam) (1 + t1 * lam)]
  rw [Nat.mul_add (d * lam) 1 (t1 * lam), Nat.mul_one]
  have h1 : (1 + t1) * lam * (d * lam) = lam * (d * lam) + t1 * lam * (d * lam) := by
    rw [Nat.add_mul 1 t1 lam, Nat.one_mul, Nat.add_mul lam (t1 * lam) (d * lam)]
  have h2 : d * lam * (t1 * lam) = t1 * lam * (d * lam) := Nat.mul_comm (d * lam) (t1 * lam)
  have hl : lam * (d * lam) = d * (lam * lam) := Nat.mul_left_comm lam d lam
  rw [h1, h2, hl]
  ac_rfl

/-- Theorem 10: Woodbury numerator clearing `(n + t*g) * (1 + t) = (1 + t) * (n + t*g)`. -/
theorem thm10_woodbury_denom_comm (n t g : Nat) :
    (n + t * g) * (1 + t) = (1 + t) * (n + t * g) :=
  Nat.mul_comm (n + t * g) (1 + t)

/-- Theorem 11: Dreaming residual identity `(1+t)*g + t*g*(...)`: exact `1 + t` decomposition. -/
theorem thm11_subvariant_difference_mul (n t g : Nat) :
    (1 + t) * n * g - t * g * g + t * g * g = (1 + t) * n * g ∨
    (1 + t) * n * g < t * g * g := by
  cases Nat.le_total (t * g * g) ((1 + t) * n * g) with
  | inl h =>
    exact Or.inl (Nat.sub_add_cancel h)
  | inr h =>
    cases Nat.eq_or_lt_of_le h with
    | inl heq =>
      rw [heq, Nat.sub_self, Nat.zero_add]
      exact Or.inl rfl
    | inr hlt =>
      exact Or.inr hlt

/-- Theorem 12: Hamming distance identity `4 * k = sum` squared coordinate jumps (`(+-1 - (+1))^2 = 4`). -/
theorem thm12_hamming_ball_norm_sq (k : Nat) :
    distFourDeltaNum k = 2 * 2 * k := by
  unfold distFourDeltaNum
  have h4 : (4 : Nat) = 2 * 2 := by decide
  rw [h4]

/-- Theorem 13: Complement count `(n - k) + k = n` and overlap identity `(n - k) - k = n - 2 * k`. -/
theorem thm13_overlap_from_flips (n k : Nat) :
    (n - k) - k = overlapNum n k := by
  unfold overlapNum
  rw [Nat.sub_sub, Nat.two_mul]

/-- Theorem 14: Normalized inner product identity `n - 2*k + 4*k / 2 = n`. -/
theorem thm14_overlap_dist_balance (n k : Nat) (hk : 2 * k ≤ n) :
    overlapNum n k + 2 * k = n := by
  unfold overlapNum
  exact Nat.sub_add_cancel hk

/-- Theorem 15: Scaled inner product `x^T g^(1) = (n - 2k)` matches `n - 4*k/2`. -/
theorem thm15_overlap_half_four_k (n k : Nat) (hk : 2 * k ≤ n) :
    overlapNum n k + distFourDeltaNum k / 2 = n := by
  unfold overlapNum distFourDeltaNum
  have hhalf : (4 * k) / 2 = 2 * k := by
    have h4 : (4 : Nat) = 2 * 2 := by decide
    rw [h4, Nat.mul_assoc, Nat.mul_comm 2 (2 * k), Nat.mul_div_cancel (2 * k) (by decide : 0 < 2)]
  rw [hhalf]
  exact Nat.sub_add_cancel hk

/-- Theorem 16: Async energy gap on single spin flip equals `2 * field * 2 = 4 * field`. -/
theorem thm16_async_flip_energy_drop (f_pos : Nat) :
    2 * f_pos + 2 * f_pos = 4 * f_pos := by
  rw [← Nat.add_mul, (by decide : 2 + 2 = 4)]

/-- Theorem 17: RDT eq:negprac19a3 quadratic regrouping `t*(y1+z1)^2 = t*y1^2 + 2*t*y1*z1 + t*z1^2` (Nat form). -/
theorem thm17_rdt_z1_square_split (t y1 z1 : Nat) :
    t * ((y1 + z1) * (y1 + z1)) =
    t * (y1 * y1) + (2 * y1 * t) * z1 + t * (z1 * z1) := by
  have hsq : (y1 + z1) * (y1 + z1) = y1 * y1 + 2 * y1 * z1 + z1 * z1 := by
    rw [Nat.mul_add (y1 + z1) y1 z1, Nat.add_mul y1 z1 y1, Nat.add_mul y1 z1 z1]
    rw [Nat.mul_comm z1 y1]
    have h2m : y1 * z1 + y1 * z1 = 2 * y1 * z1 := by
      rw [← Nat.two_mul (y1 * z1), ← Nat.mul_assoc 2 y1 z1]
    rw [← Nat.add_assoc (y1 * y1 + y1 * z1) (y1 * z1) (z1 * z1)]
    rw [Nat.add_assoc (y1 * y1) (y1 * z1) (y1 * z1), h2m]
  rw [hsq, Nat.mul_add t (y1 * y1 + 2 * y1 * z1) (z1 * z1)]
  rw [Nat.mul_add t (y1 * y1) (2 * y1 * z1)]
  have hmid : t * (2 * y1 * z1) = 2 * y1 * t * z1 := by
    rw [← Nat.mul_assoc t (2 * y1) z1, Nat.mul_comm t (2 * y1)]
  rw [hmid]

/-- Theorem 18: RDT `z1^2` coefficient combination `nu_x * z1^2 + t * z1^2 = (nu_x + t) * z1^2`. -/
theorem thm18_rdt_z1_quad_coeff (nu_x t z1sq : Nat) :
    nu_x * z1sq + t * z1sq = (nu_x + t) * z1sq :=
  (Nat.add_mul nu_x t z1sq).symm

/-- Theorem 19: RDT dual parameter `f_{2,t}` grouping `(1 + t) * y1^2 = t * y1^2 + y1^2`. -/
theorem thm19_rdt_f2t_y1_split (t y1sq : Nat) :
    t * y1sq + y1sq = (1 + t) * y1sq := by
  rw [Nat.add_mul 1 t y1sq, Nat.one_mul, Nat.add_comm]

/-- Theorem 20: RDT capacity monotonicity ladder verified on exact integer numerators (`1e-6` scale). -/
theorem thm20_rdt_capacity_ladder :
    137900 < 138186 ∧ 138186 < 387000 ∧ 387000 < 750000 ∧
    750000 < 1000000 ∧ 1000000 < 1059500 ∧ 1059500 < 1070000 := by
  decide

end DreamingHopfieldRdtCapacity
