namespace FractionalStructuralMemoryPencil

/-- Scalar structural memory-pencil quadratic symbol `s^2 * m + phi * c + k`. -/
def pencilSymbol (s phi m c k : Int) : Int := (s * s) * m + phi * c + k

/-- Determinant preservation under unimodular multiplier `u * d` with `u = 1`. -/
def leftEquivDet (u detP : Int) : Int := u * detP

theorem pencilSymbol_nonneg {s phi m c k : Int}
    (hp : 0 <= phi) (hm : 0 <= m) (hc : 0 <= c) (hk : 0 <= k) :
    0 <= pencilSymbol s phi m c k := by
  dsimp [pencilSymbol]
  have hs2 : 0 <= s * s := by
    cases Int.le_total 0 s with
    | inl h => exact Int.mul_nonneg h h
    | inr hn =>
      have h0 : 0 <= -s := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg hs2 hm) (Int.mul_nonneg hp hc)) hk

theorem pencilSymbol_strict_pos_stiffness {s phi m c k : Int}
    (hp : 0 <= phi) (hm : 0 <= m) (hc : 0 <= c) (hk : 0 < k) :
    0 < pencilSymbol s phi m c k := by
  dsimp [pencilSymbol]
  have hs2 : 0 <= s * s := by
    cases Int.le_total 0 s with
    | inl h => exact Int.mul_nonneg h h
    | inr hn =>
      have h0 : 0 <= -s := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  have hmc : 0 <= (s * s) * m + phi * c := Int.add_nonneg (Int.mul_nonneg hs2 hm) (Int.mul_nonneg hp hc)
  have hsum := Int.add_lt_add_of_le_of_lt hmc hk
  rw [Int.add_zero] at hsum
  exact hsum

theorem pencilSymbol_even_freq (s phi m c k : Int) :
    pencilSymbol (-s) phi m c k = pencilSymbol s phi m c k := by
  dsimp [pencilSymbol]
  rw [Int.neg_mul_neg s s]

theorem pencilSymbol_zero_freq (phi m c k : Int) :
    pencilSymbol 0 phi m c k = phi * c + k := by
  dsimp [pencilSymbol]
  rw [Int.zero_mul, Int.zero_add]

theorem pencilSymbol_zero_memory (s m c k : Int) :
    pencilSymbol s 0 m c k = (s * s) * m + k := by
  dsimp [pencilSymbol]
  rw [Int.zero_mul, Int.add_zero]

theorem pencilSymbol_linear_coeff (lam s phi m c k : Int) :
    pencilSymbol s phi (lam * m) (lam * c) (lam * k) = lam * pencilSymbol s phi m c k := by
  dsimp [pencilSymbol]
  rw [← Int.mul_assoc (s * s) lam m, Int.mul_comm (s * s) lam, Int.mul_assoc lam (s * s) m]
  rw [← Int.mul_assoc phi lam c, Int.mul_comm phi lam, Int.mul_assoc lam phi c]
  rw [← Int.mul_add lam ((s * s) * m) (phi * c), ← Int.mul_add lam ((s * s) * m + phi * c) k]

theorem pencilSymbol_monotone_stiffness {s phi m c k1 k2 : Int} (h : k1 <= k2) :
    pencilSymbol s phi m c k1 <= pencilSymbol s phi m c k2 := by
  dsimp [pencilSymbol]
  exact Int.add_le_add_left h ((s * s) * m + phi * c)

theorem pencilSymbol_monotone_memory {s phi1 phi2 m c k : Int}
    (hp : phi1 <= phi2) (hc : 0 <= c) :
    pencilSymbol s phi1 m c k <= pencilSymbol s phi2 m c k := by
  dsimp [pencilSymbol]
  exact Int.add_le_add_right (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hp hc) ((s * s) * m)) k

theorem leftEquivDet_unimodular (detP : Int) : leftEquivDet 1 detP = detP := by
  dsimp [leftEquivDet]
  exact Int.one_mul detP

theorem leftEquivDet_regular {u detP : Int} (hu : 0 < u) (hd : 0 < detP) :
    0 < leftEquivDet u detP := by
  dsimp [leftEquivDet]
  exact Int.mul_pos hu hd

theorem rayleigh_energy_split (ke de pe : Int) : ke + de + pe = ke + (de + pe) :=
  Int.add_assoc ke de pe

theorem stiffness_symm_offdiag (k12 z1 z2 : Int) :
    z1 * (k12 * z2) = z2 * (k12 * z1) := by
  rw [← Int.mul_assoc z1 k12 z2, Int.mul_comm z1 k12, Int.mul_assoc k12 z1 z2]
  rw [Int.mul_comm z1 z2, ← Int.mul_assoc k12 z2 z1, Int.mul_comm k12 z2, Int.mul_assoc z2 k12 z1]

theorem resolvent_forcing_balance (lhs rhs : Int) (h : lhs = rhs) : lhs - rhs = 0 := by
  rw [h, Int.sub_self]

theorem dof_matrix_entries_pos {n : Nat} (hn : 1 <= n) : 0 < n * n :=
  Nat.mul_pos hn hn

theorem inertia_sum_conserve (k1 k2 d : Int) (h : k1 = k2) : k1 + d = k2 + d := by
  rw [h]

theorem mass_pos_scale {m : Int} (hm : 0 < m) : 0 < 2 * m :=
  Int.mul_pos (by decide : (0 : Int) < 2) hm

theorem damping_viscous_limit {c1 c2 : Int} (h : c1 <= c2) : 0 <= c2 - c1 :=
  Int.sub_nonneg.mpr h

theorem structural_mode_deg_add (d1 d2 : Nat) : d1 + d2 = d2 + d1 := Nat.add_comm d1 d2

theorem modal_residual_norm_sq_nonneg (r1 r2 : Int) : 0 <= r1 * r1 + r2 * r2 := by
  have hsq1 : 0 <= r1 * r1 := by
    cases Int.le_total 0 r1 with
    | inl h => exact Int.mul_nonneg h h
    | inr hn =>
      have h0 : 0 <= -r1 := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  have hsq2 : 0 <= r2 * r2 := by
    cases Int.le_total 0 r2 with
    | inl h => exact Int.mul_nonneg h h
    | inr hn =>
      have h0 : 0 <= -r2 := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg hsq1 hsq2

theorem memory_order_bracket_pos {a b : Nat} (ha : a < b) : 0 < b - a :=
  Nat.sub_pos_of_lt ha

end FractionalStructuralMemoryPencil
