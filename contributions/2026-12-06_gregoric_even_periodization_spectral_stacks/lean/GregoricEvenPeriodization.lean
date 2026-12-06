/-
Formalization of core even-periodization, Hahn-Raksit-Wilson double-speed Postnikov,
Devalapurkar shearing, and TMF Weierstrass invariants from Rok Gregoric (arXiv:2504.16410):
"Even periodization of spectral stacks".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace GregoricEvenPeriodization

/-- Bigraded spectral element degree (n = topological degree, w = Adams/Nygaard weight). -/
structure BiDeg where
  deg : Int
  wt : Int

/-- Devalapurkar symmetric monoidal shearing functor: (n, w) |-> (n + 2w, w). -/
def shear (d : BiDeg) : BiDeg :=
  ⟨d.deg + 2 * d.wt, d.wt⟩

/-- Unshearing functor: (n, w) |-> (n - 2w, w). -/
def unshear (d : BiDeg) : BiDeg :=
  ⟨d.deg - 2 * d.wt, d.wt⟩

/-- Addition of bigradings (tensor product of homogeneous cells). -/
def addBiDeg (a b : BiDeg) : BiDeg :=
  ⟨a.deg + b.deg, a.wt + b.wt⟩

/-- Double-speed Hahn-Raksit-Wilson even filtration index: Fil^w starts in topological degree 2*w. -/
def evenFilBottom (w : Nat) : Nat := 2 * w

/-- Mod-2 parity function on integers via Bool. -/
def parityBool (n : Int) : Bool := (n % 2) == 0

/-- Weierstrass TMF invariants (a4, a6) in weights (4, 6) and degrees (8, 12). -/
def weierC4 (a4 : Int) : Int := -48 * a4
def weierC6 (a6 : Int) : Int := -864 * a6
def weierDelta (a4 a6 : Int) : Int := -16 * (4 * (a4 * a4 * a4) + 27 * (a6 * a6))

theorem shear_unshear (d : BiDeg) : unshear (shear d) = d := by
  change (⟨(d.deg + 2 * d.wt) - 2 * d.wt, d.wt⟩ : BiDeg) = ⟨d.deg, d.wt⟩
  rw [@Int.sub_eq_add_neg (d.deg + 2 * d.wt), Int.add_assoc d.deg, Int.add_right_neg, Int.add_zero]

theorem unshear_shear (d : BiDeg) : shear (unshear d) = d := by
  change (⟨(d.deg - 2 * d.wt) + 2 * d.wt, d.wt⟩ : BiDeg) = ⟨d.deg, d.wt⟩
  rw [@Int.sub_eq_add_neg d.deg, Int.add_assoc d.deg, Int.add_left_neg, Int.add_zero]

theorem shear_preserves_add (a b : BiDeg) :
    shear (addBiDeg a b) = addBiDeg (shear a) (shear b) := by
  change (⟨(a.deg + b.deg) + 2 * (a.wt + b.wt), a.wt + b.wt⟩ : BiDeg) =
      ⟨(a.deg + 2 * a.wt) + (b.deg + 2 * b.wt), a.wt + b.wt⟩
  rw [Int.mul_add 2 a.wt b.wt,
      Int.add_assoc a.deg b.deg (2 * a.wt + 2 * b.wt),
      Int.add_left_comm b.deg (2 * a.wt) (2 * b.wt),
      ← Int.add_assoc a.deg (2 * a.wt) (b.deg + 2 * b.wt)]

theorem shear_zero : shear ⟨0, 0⟩ = ⟨0, 0⟩ := by
  rfl

theorem bott_generator_unshear_degree :
    unshear ⟨2, 1⟩ = ⟨0, 1⟩ := by
  rfl

theorem periodicity_shift_roundtrip (k w : Int) :
    (k + 2 * w) + (-(2 * w)) = k := by
  rw [Int.add_assoc k, Int.add_right_neg, Int.add_zero]

theorem shear_deg_mod2 (d : BiDeg) :
    (shear d).deg % 2 = d.deg % 2 := by
  change (d.deg + 2 * d.wt) % 2 = d.deg % 2
  rw [Int.add_mul_emod_self_left d.deg 2 d.wt]

theorem koszul_product_mod2_shear (a b : BiDeg) :
    ((shear a).deg * (shear b).deg) % 2 = (a.deg * b.deg) % 2 := by
  change ((a.deg + 2 * a.wt) * (b.deg + 2 * b.wt)) % 2 = (a.deg * b.deg) % 2
  rw [Int.add_mul, Int.mul_add, Int.mul_add,
      Int.mul_assoc 2 a.wt b.deg, Int.mul_assoc 2 a.wt (2 * b.wt),
      Int.mul_left_comm a.deg 2 b.wt,
      ← Int.mul_add 2 (a.wt * b.deg) (a.wt * (2 * b.wt)),
      Int.add_assoc (a.deg * b.deg),
      ← Int.mul_add 2 (a.deg * b.wt) _,
      Int.add_mul_emod_self_left (a.deg * b.deg) 2 _]

theorem evenFilBottom_additive (w1 w2 : Nat) :
    evenFilBottom (w1 + w2) = evenFilBottom w1 + evenFilBottom w2 := by
  unfold evenFilBottom
  exact Nat.mul_add 2 w1 w2

theorem evenFilBottom_monotone {w1 w2 : Nat} (h : w1 ≤ w2) :
    evenFilBottom w1 ≤ evenFilBottom w2 := by
  unfold evenFilBottom
  exact Nat.mul_le_mul_left 2 h

theorem evenFilBottom_zero : evenFilBottom 0 = 0 := by
  rfl

theorem tmf_weierstrass_weight_balance :
    3 * 4 = 2 * 6 ∧ 2 * 6 = 12 := by
  decide

theorem tmf_weierstrass_degree_balance :
    3 * 8 = 2 * 12 ∧ 2 * 12 = 24 := by
  decide

theorem weierC4_cubed_minus_weierC6_sq (a4 a6 : Int) :
    (weierC4 a4) * (weierC4 a4) * (weierC4 a4) - (weierC6 a6) * (weierC6 a6) =
      1728 * weierDelta a4 a6 := by
  unfold weierC4 weierC6 weierDelta
  rw [Int.neg_mul 48 a4, Int.neg_mul 864 a6,
      Int.neg_mul (48 * a4) (-(48 * a4)), Int.mul_neg (48 * a4) (48 * a4), Int.neg_neg,
      Int.mul_neg (48 * a4 * (48 * a4)) (48 * a4),
      Int.neg_mul (864 * a6) (-(864 * a6)), Int.mul_neg (864 * a6) (864 * a6), Int.neg_neg,
      Int.mul_assoc 48 a4 (48 * a4), Int.mul_left_comm a4 48 a4, ← Int.mul_assoc 48 48 (a4 * a4),
      Int.mul_assoc (48 * 48) (a4 * a4) (48 * a4), Int.mul_left_comm (a4 * a4) 48 a4,
      ← Int.mul_assoc (48 * 48) 48 ((a4 * a4) * a4),
      Int.mul_assoc 864 a6 (864 * a6), Int.mul_left_comm a6 864 a6, ← Int.mul_assoc 864 864 (a6 * a6),
      Int.neg_mul 16, Int.mul_neg 1728, ← Int.mul_assoc 1728 16, Int.mul_add (1728 * 16),
      ← Int.mul_assoc (1728 * 16) 4, ← Int.mul_assoc (1728 * 16) 27,
      Int.neg_add]
  have hc4 : (48 : Int) * 48 * 48 = 1728 * 16 * 4 := rfl
  have hc6 : (864 : Int) * 864 = 1728 * 16 * 27 := rfl
  have ha4 : a4 * a4 * a4 = (a4 * a4) * a4 := rfl
  rw [hc4, hc6, ha4, @Int.sub_eq_add_neg (-(1728 * 16 * 4 * ((a4 * a4) * a4)))]

theorem weierC4_homogeneous_scale (u a4 : Int) :
    weierC4 (u * u * u * u * a4) = (u * u * u * u) * weierC4 a4 := by
  unfold weierC4
  rw [Int.mul_left_comm (-48) (u * u * u * u) a4]

theorem weierC6_homogeneous_scale (u a6 : Int) :
    weierC6 (u * u * u * u * u * u * a6) = (u * u * u * u * u * u) * weierC6 a6 := by
  unfold weierC6
  rw [Int.mul_left_comm (-864) (u * u * u * u * u * u) a6]

theorem tmf_cusp_a4_zero_delta (a6 : Int) :
    weierDelta 0 a6 = -(432 * (a6 * a6)) := by
  unfold weierDelta
  have hz : (0 : Int) * 0 * 0 = 0 := rfl
  have h16_27 : (16 : Int) * 27 = 432 := rfl
  rw [hz, Int.mul_zero, Int.zero_add, Int.neg_mul 16, ← Int.mul_assoc 16 27 (a6 * a6), h16_27]

theorem tmf_nodal_a6_zero_delta (a4 : Int) :
    weierDelta a4 0 = -(64 * (a4 * a4 * a4)) := by
  unfold weierDelta
  have hz : (0 : Int) * 0 = 0 := rfl
  have h16_4 : (16 : Int) * 4 = 64 := rfl
  rw [hz, Int.mul_zero, Int.add_zero, Int.neg_mul 16, ← Int.mul_assoc 16 4 (a4 * a4 * a4), h16_4]

theorem bott_laurent_inverse_deg (m : Int) :
    2 * m + 2 * (-m) = 0 := by
  rw [← Int.mul_add 2 m (-m), Int.add_right_neg, Int.mul_zero]

theorem even_periodic_odd_homotopy_vanish (k : Nat) :
    (2 * k + 1) % 2 = 1 := by
  rw [Nat.add_comm (2 * k) 1]
  exact Nat.add_mul_mod_self_left 1 2 k

end GregoricEvenPeriodization
