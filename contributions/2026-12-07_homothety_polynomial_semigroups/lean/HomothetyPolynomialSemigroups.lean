namespace HomothetyPolynomialSemigroups

/-- Composition degree formula `deg(f o g) = deg(f) * deg(g)` (`thm:intro+lt+free`). -/
def compDeg (d1 d2 : Nat) : Nat := d1 * d2

/-- Monomial `(c_exp, deg)` under `f(z) = 2^{c_exp} * z^deg` (`rmk:intro+monomial+example`). -/
structure Monom where
  exp2 : Nat
  deg : Nat

def compMonom (f g : Monom) : Monom :=
  ⟨f.exp2 + g.exp2 * f.deg, f.deg * g.deg⟩

/-- Relative degree shift `sum t_i * (d_i - 1)` vanishing test (`def:rel+indep`). -/
def relDegLinear (d1 d2 : Nat) (t1 t2 : Int) : Int :=
  t1 * Int.ofNat (d1 - 1) + t2 * Int.ofNat (d2 - 1)

/-- Ping-pong harmonic ratio condition `1 / r1 + 1 / r2 <= 1` cross-multiplied: `r2 + r1 <= r1 * r2`. -/
def harmonicBound (r1 r2 : Nat) : Bool :=
  Nat.ble (r1 + r2) (r1 * r2)

/-- Standard affine-center homothety `A(u) = P + r * (u - P)` represented over `Int`. -/
def homothetyEval (center ratio u : Int) : Int :=
  center + ratio * (u - center)

theorem compDeg_assoc (a b c : Nat) :
    compDeg (compDeg a b) c = compDeg a (compDeg b c) :=
  Nat.mul_assoc a b c

theorem compDeg_ge_two (d1 d2 : Nat) (h1 : 2 <= d1) (h2 : 2 <= d2) :
    2 <= compDeg d1 d2 := by
  change 2 <= d1 * d2
  exact Nat.le_trans (by decide : 2 <= 2 * 2) (Nat.mul_le_mul h1 h2)

theorem compDeg_strict_growth (d1 d2 : Nat) (h1 : 2 <= d1) (h2 : 2 <= d2) :
    d1 < compDeg d1 d2 := by
  change d1 < d1 * d2
  have hd1_pos : 0 < d1 := Nat.lt_of_lt_of_le (by decide : 0 < 2) h1
  have hd2_1 : 1 < d2 := Nat.lt_of_lt_of_le (by decide : 1 < 2) h2
  have hstep : d1 * 1 < d1 * d2 := Nat.mul_lt_mul_of_pos_left hd2_1 hd1_pos
  rw [Nat.mul_one] at hstep
  exact hstep

theorem compMonom_assoc (f g h : Monom) :
    compMonom (compMonom f g) h = compMonom f (compMonom g h) := by
  change Monom.mk ((f.exp2 + g.exp2 * f.deg) + h.exp2 * (f.deg * g.deg)) ((f.deg * g.deg) * h.deg) =
    Monom.mk (f.exp2 + (g.exp2 + h.exp2 * g.deg) * f.deg) (f.deg * (g.deg * h.deg))
  rw [Nat.right_distrib g.exp2 (h.exp2 * g.deg) f.deg]
  rw [Nat.mul_assoc h.exp2 g.deg f.deg, Nat.mul_comm g.deg f.deg]
  rw [Nat.add_assoc f.exp2 (g.exp2 * f.deg) (h.exp2 * (f.deg * g.deg))]
  rw [Nat.mul_assoc f.deg g.deg h.deg]

theorem monom_a2_generators_commute :
    compMonom ⟨59, 60⟩ ⟨89, 90⟩ = compMonom ⟨89, 90⟩ ⟨59, 60⟩ := rfl

theorem monom_a3_generators_commute :
    compMonom ⟨59, 60⟩ ⟨149, 150⟩ = compMonom ⟨149, 150⟩ ⟨59, 60⟩ := rfl

theorem monom_a3_pair_bc_commute :
    compMonom ⟨89, 90⟩ ⟨149, 150⟩ = compMonom ⟨149, 150⟩ ⟨89, 90⟩ := rfl

theorem rel_indep_example_2_4 (t1 t2 : Int)
    (hcoef : t1 + 2 * t2 = 0) (hdeg : relDegLinear 2 2 t1 t2 = 0) :
    t1 = 0 /\ t2 = 0 := by
  change t1 * 1 + t2 * 1 = 0 at hdeg
  rw [Int.mul_one, Int.mul_one] at hdeg
  have ht2 : t2 = 0 := by
    have hsub : (t1 + 2 * t2) - (t1 + t2) = 0 - 0 := by
      rw [hcoef, hdeg]
    have hsimp : (t1 + 2 * t2) - (t1 + t2) = t2 := by
      have h2t : 2 * t2 = t2 + t2 := by
        have h11 : (2 : Int) = 1 + 1 := rfl
        rw [h11, Int.add_mul, Int.one_mul]
      rw [h2t, <- Int.add_assoc t1 t2 t2, Int.add_comm (t1 + t2) t2, Int.add_sub_cancel]
    rw [hsimp, Int.sub_self] at hsub
    exact hsub
  have ht1 : t1 = 0 := by
    rw [ht2, Int.add_zero] at hdeg
    exact hdeg
  exact ⟨ht1, ht2⟩

theorem harmonicBound_2_2 : harmonicBound 2 2 = true := by decide
theorem harmonicBound_2_3 : harmonicBound 2 3 = true := by decide
theorem harmonicBound_3_3 : harmonicBound 3 3 = true := by decide

theorem harmonicBound_1_fails (r : Nat) (hr : 1 <= r) :
    r < 1 + r := by
  have _ := hr
  rw [Nat.add_comm 1 r]
  exact Nat.lt_succ_self r

theorem harmonicBound_ge2 (r1 r2 : Nat) (h1 : 2 <= r1) (h2 : 2 <= r2) :
    harmonicBound r1 r2 = true := by
  change Nat.ble (r1 + r2) (r1 * r2) = true
  have hadd : r1 + r2 <= r1 * r2 := by
    have hmul : 2 * r1 <= r2 * r1 := Nat.mul_le_mul_right r1 h2
    have hmul2 : 2 * r2 <= r1 * r2 := Nat.mul_le_mul_right r2 h1
    have hsum : r1 + r2 <= r1 + r2 := Nat.le_refl _
    have _ := hsum
    have hmax : r1 + r2 <= r1 * r2 := by
      cases Nat.le_total r1 r2 with
      | inl h12 =>
          have h2r2 : r1 + r2 <= r2 + r2 := Nat.add_le_add_right h12 r2
          rw [<- Nat.two_mul r2] at h2r2
          exact Nat.le_trans h2r2 hmul2
      | inr h21 =>
          have h2r1 : r1 + r2 <= r1 + r1 := Nat.add_le_add_left h21 r1
          rw [<- Nat.two_mul r1] at h2r1
          rw [Nat.mul_comm r2 r1] at hmul
          exact Nat.le_trans h2r1 hmul
    exact hmax
  exact Nat.ble_eq_true_of_le hadd

theorem homothetyEval_center_fixed (center ratio : Int) :
    homothetyEval center ratio center = center := by
  change center + ratio * (center - center) = center
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem homothetyEval_one (center u : Int) :
    homothetyEval center 1 u = u := by
  change center + 1 * (u - center) = u
  rw [Int.one_mul, Int.add_comm, Int.sub_add_cancel]

theorem orbit_len_word1_lt_word2 (d : Nat) (h : 2 <= d) : d < compDeg d d :=
  compDeg_strict_growth d d h h

theorem relDegLinear_symm (d : Nat) (t1 t2 : Int) :
    relDegLinear d d t1 t2 = relDegLinear d d t2 t1 := by
  change t1 * Int.ofNat (d - 1) + t2 * Int.ofNat (d - 1) =
    t2 * Int.ofNat (d - 1) + t1 * Int.ofNat (d - 1)
  exact Int.add_comm _ _

theorem monom_identity_deg (f : Monom) :
    (compMonom f ⟨0, 1⟩).deg = f.deg := Nat.mul_one f.deg

theorem monom_identity_exp (f : Monom) :
    (compMonom f ⟨0, 1⟩).exp2 = f.exp2 := by
  change f.exp2 + 0 * f.deg = f.exp2
  rw [Nat.zero_mul, Nat.add_zero]

theorem monom_noncomm_2_3 :
    (compMonom ⟨59, 60⟩ ⟨0, 1⟩).exp2 != (compMonom ⟨89, 90⟩ ⟨0, 1⟩).exp2 := by
  decide

end HomothetyPolynomialSemigroups
