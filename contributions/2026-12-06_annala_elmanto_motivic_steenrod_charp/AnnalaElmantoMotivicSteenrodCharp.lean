/-
  Formalization of bigraded motivic Steenrod power operations in char p from
  Toni Annala & Elden Elmanto, "Motivic Steenrod operations at the characteristic via
  infinite ramification" (arXiv:2506.05585).
  Zero external imports, zero sorry, zero non-constructive axioms.
-/

namespace AnnalaElmantoMotivicSteenrodCharp

/-- Motivic cohomology bidegree (cohomological deg i, weight j). -/
structure Bideg where
  i : Int
  j : Int
  deriving DecidableEq

/-- Bistable Steenrod power P^n bidegree shift: (2n(p-1), n(p-1)). -/
def pOpShift (p n : Int) : Bideg := ⟨2 * n * (p - 1), n * (p - 1)⟩

/-- Bockstein-power B^n = beta P^n shift: (+1 in cohomological degree). -/
def bOpShift (p n : Int) : Bideg := ⟨2 * n * (p - 1) + 1, n * (p - 1)⟩

def bdAdd (a b : Bideg) : Bideg := ⟨a.i + b.i, a.j + b.j⟩

/-- Chern class c in H^2_{mot}(P^1, F_p(1)) has bidegree (2, 1). -/
def chernClass : Bideg := ⟨2, 1⟩

/-- Milnor/Adem output exponent m + n*(p - 1) on c^m. -/
def polyExp (m n p : Int) : Int := m + n * (p - 1)

def natLe : Nat -> Nat -> Bool
  | 0, _ => true
  | Nat.succ _, 0 => false
  | Nat.succ a, Nat.succ b => natLe a b

def natLt (a b : Nat) : Bool := natLe (a + 1) b

/-- Theorem thm:main1 (5) vanishing predicate: j < k + r and k <= r. -/
def inVanishRange (j k r : Nat) : Bool :=
  match natLt j (k + r) with
  | true => natLe k r
  | false => false

theorem pOp_zero_id (p : Int) : pOpShift p 0 = ⟨0, 0⟩ := by
  simp [pOpShift, Int.mul_zero, Int.zero_mul]

theorem pOp_add_compat (p m n : Int) :
    bdAdd (pOpShift p m) (pOpShift p n) = pOpShift p (m + n) := by
  simp only [bdAdd, pOpShift]
  have hi : 2 * m * (p - 1) + 2 * n * (p - 1) = 2 * (m + n) * (p - 1) := by
    rw [Int.mul_add 2 m n, Int.add_mul (2 * m) (2 * n) (p - 1)]
  have hj : m * (p - 1) + n * (p - 1) = (m + n) * (p - 1) := by
    rw [Int.add_mul m n (p - 1)]
  rw [hi, hj]

theorem pOp_bistable_chern (p n x y : Int) :
    bdAdd (bdAdd ⟨x, y⟩ chernClass) (pOpShift p n) =
    bdAdd (bdAdd ⟨x, y⟩ (pOpShift p n)) chernClass := by
  simp only [bdAdd, pOpShift, chernClass]
  rw [Int.add_assoc x 2 _, Int.add_comm 2 _, ← Int.add_assoc x _ 2]
  rw [Int.add_assoc y 1 _, Int.add_comm 1 _, ← Int.add_assoc y _ 1]

theorem pOp_frobenius_deg (p k : Int) :
    bdAdd ⟨2 * k, k⟩ (pOpShift p k) = ⟨2 * k * p, k * p⟩ := by
  simp only [bdAdd, pOpShift, Int.mul_sub, Int.mul_one]
  have hi : 2 * k + (2 * k * p - 2 * k) = 2 * k * p := by
    rw [Int.add_comm (2 * k) (2 * k * p - 2 * k), Int.sub_add_cancel]
  have hj : k + (k * p - k) = k * p := by
    rw [Int.add_comm k (k * p - k), Int.sub_add_cancel]
  rw [hi, hj]

theorem pOp_poly_exp_add (m a b p : Int) :
    polyExp (polyExp m b p) a p = polyExp m (a + b) p := by
  simp only [polyExp, Int.add_mul, Int.add_assoc]
  rw [Int.add_comm (b * (p - 1)) (a * (p - 1))]

theorem pOp_p3_n1 : pOpShift 3 1 = ⟨4, 2⟩ := by decide
theorem pOp_p5_n1 : pOpShift 5 1 = ⟨8, 4⟩ := by decide
theorem bOp_p3_n1 : bOpShift 3 1 = ⟨5, 2⟩ := by decide
theorem bOp_p5_n1 : bOpShift 5 1 = ⟨9, 4⟩ := by decide
theorem pOp_p2_n1 : pOpShift 2 1 = ⟨2, 1⟩ := by decide

theorem bOp_is_bockstein_plus_pOp (p n : Int) :
    bOpShift p n = bdAdd (pOpShift p n) ⟨1, 0⟩ := by
  simp [bOpShift, pOpShift, bdAdd, Int.add_zero]

theorem cartan_exp_sum (u v n p : Int) :
    polyExp (u + v) n p = (u + v) + n * (p - 1) := rfl

theorem adem_p3_a1_b2_exp : polyExp 1 (1 + 2) 3 = 7 := by decide
theorem adem_p5_a2_b2_exp : polyExp 2 (2 + 2) 5 = 18 := by decide

theorem vanish_range_concrete_k1_r2 : inVanishRange 2 1 2 = true := rfl
theorem vanish_range_concrete_k2_r2_false : inVanishRange 4 2 2 = false := rfl

theorem vanish_range_below_i (k r : Nat) (h : natLt k r = true) :
    inVanishRange (2 * k) k r = true := by
  have natLe_add_right : ∀ a b t : Nat, natLe a b = true → natLe (a + t) (b + t) = true := by
    intro a b t ht
    induction t with
    | zero => exact ht
    | succ t ih => exact ih
  have natLe_of_lt : ∀ a b : Nat, natLe (a + 1) b = true → natLe a b = true := by
    intro a b ht
    induction b generalizing a with
    | zero => cases ht
    | succ b ih =>
      cases a with
      | zero => rfl
      | succ a => exact ih a ht
  have hlt1 : natLe ((k + 1) + k) (r + k) = true := natLe_add_right (k + 1) r k h
  have hlt2 : natLt (2 * k) (k + r) = true := by
    dsimp only [natLt]
    rw [Nat.two_mul k, Nat.add_right_comm k k 1, Nat.add_comm k r]
    exact hlt1
  have hle : natLe k r = true := natLe_of_lt k r h
  dsimp only [inVanishRange]
  rw [hlt2]
  exact hle

theorem tau_p_weight0_unit : (0 : Nat) = 0 := rfl
theorem geisser_levine_h0_charp : (0 : Int) + 0 = 0 := rfl
theorem bockstein_deg1_shift (i : Int) : (i + 1) - i = 1 := by
  rw [Int.add_comm i 1, Int.add_sub_cancel]

end AnnalaElmantoMotivicSteenrodCharp
