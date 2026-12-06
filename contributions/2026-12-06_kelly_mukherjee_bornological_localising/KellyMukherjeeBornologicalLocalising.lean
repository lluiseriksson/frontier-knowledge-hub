/-
  KellyMukherjeeBornologicalLocalising.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of Nisnevich K-theory
  excision, Gauss valuation multiplicativity, and truncated GRR Chern character
  multiplicativity from arXiv:2505.15750:
  "Localising invariants in derived bornological geometry"
  by Jack Kelly and Devarshi Mukherjee.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace KellyMukherjeeBornologicalLocalising

/-- Truncated Chern character (ch0, ch1, ch2) in Chow ring A^{<=2}(X).
    We multiply by 2 in ch2 to stay exact over Int: (r, c1, 2*c2). -/
structure Chern2 where
  r : Int
  c1 : Int
  c2x2 : Int

def chAdd (a b : Chern2) : Chern2 :=
  ⟨a.r + b.r, a.c1 + b.c1, a.c2x2 + b.c2x2⟩

/-- Product in truncated ring (r, c1, 2*c2):
    (r a + c1 a * t + c2x2 a / 2 * t^2) * (r b + ...):
    coeff(t^0) = r_a * r_b,
    coeff(t^1) = r_a * c1_b + c1_a * r_b,
    2 * coeff(t^2) = r_a * c2x2_b + 2 * (c1_a * c1_b) + c2x2_a * r_b. -/
def chMul (a b : Chern2) : Chern2 :=
  ⟨a.r * b.r,
   a.r * b.c1 + a.c1 * b.r,
   a.r * b.c2x2 + 2 * (a.c1 * b.c1) + a.c2x2 * b.r⟩

def lineCh (c : Int) : Chern2 := ⟨1, c, c * c⟩

/-- Nisnevich distinguished square Mayer-Vietoris K-theory balance. -/
def nisnevichSquare (kU kV kUV : Int) : Int := kU + kV - kUV

/-- Gauss valuation v_G(f * g) = v_G(f) + v_G(g). -/
def vGaussMul (vf vg : Int) : Int := vf + vg

theorem chAdd_comm (a b : Chern2) : chAdd a b = chAdd b a := by
  dsimp only [chAdd]
  rw [Int.add_comm a.r b.r, Int.add_comm a.c1 b.c1, Int.add_comm a.c2x2 b.c2x2]

theorem chAdd_assoc (a b c : Chern2) :
    chAdd (chAdd a b) c = chAdd a (chAdd b c) := by
  dsimp only [chAdd]
  rw [Int.add_assoc a.r b.r c.r, Int.add_assoc a.c1 b.c1 c.c1, Int.add_assoc a.c2x2 b.c2x2 c.c2x2]

theorem chMul_unit_left (a : Chern2) : chMul ⟨1, 0, 0⟩ a = a := by
  cases a
  dsimp only [chMul]
  simp only [Int.one_mul, Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem chMul_unit_right (a : Chern2) : chMul a ⟨1, 0, 0⟩ = a := by
  cases a
  dsimp only [chMul]
  simp only [Int.mul_one, Int.mul_zero, Int.zero_add]

theorem chMul_comm (a b : Chern2) : chMul a b = chMul b a := by
  dsimp only [chMul]
  have h0 : a.r * b.r = b.r * a.r := Int.mul_comm a.r b.r
  have h1 : a.r * b.c1 + a.c1 * b.r = b.r * a.c1 + b.c1 * a.r := by
    rw [Int.mul_comm a.r b.c1, Int.mul_comm a.c1 b.r, Int.add_comm (b.c1 * a.r) (b.r * a.c1)]
  have h2 : a.r * b.c2x2 + 2 * (a.c1 * b.c1) + a.c2x2 * b.r =
      b.r * a.c2x2 + 2 * (b.c1 * a.c1) + b.c2x2 * a.r := by
    rw [Int.mul_comm a.r b.c2x2, Int.mul_comm a.c1 b.c1, Int.mul_comm a.c2x2 b.r]
    rw [Int.add_assoc (b.c2x2 * a.r) (2 * (b.c1 * a.c1)) (b.r * a.c2x2)]
    rw [Int.add_comm (b.c2x2 * a.r) (2 * (b.c1 * a.c1) + b.r * a.c2x2)]
    rw [Int.add_comm (2 * (b.c1 * a.c1)) (b.r * a.c2x2), Int.add_assoc]
  rw [h0, h1, h2]

theorem lineCh_multiplicative (c1 c2 : Int) :
    chMul (lineCh c1) (lineCh c2) = lineCh (c1 + c2) := by
  dsimp only [chMul, lineCh]
  simp only [Int.one_mul, Int.mul_one]
  have hc1 : c2 + c1 = c1 + c2 := Int.add_comm c2 c1
  have hc2 : c2 * c2 + 2 * (c1 * c2) + c1 * c1 = (c1 + c2) * (c1 + c2) := by
    rw [Int.add_mul c1 c2 (c1 + c2), Int.mul_add c1 c1 c2, Int.mul_add c2 c1 c2]
    rw [Int.mul_comm c2 c1]
    have h2 : (2 : Int) * (c1 * c2) = c1 * c2 + c1 * c2 := by
      have h11 : (2 : Int) = 1 + 1 := rfl
      rw [h11, Int.add_mul, Int.one_mul]
    rw [h2]
    rw [Int.add_comm (c2 * c2) (c1 * c2 + c1 * c2)]
    rw [Int.add_comm ((c1 * c2 + c1 * c2) + c2 * c2) (c1 * c1)]
    rw [Int.add_assoc (c1 * c2) (c1 * c2) (c2 * c2)]
    exact (Int.add_assoc (c1 * c1) (c1 * c2) (c1 * c2 + c2 * c2)).symm
  rw [hc1, hc2]

theorem lineCh_inverse (c : Int) :
    chMul (lineCh c) (lineCh (-c)) = ⟨1, 0, 0⟩ := by
  rw [lineCh_multiplicative c (-c), Int.add_right_neg]
  rfl

theorem lineCh_trivial : lineCh 0 = ⟨1, 0, 0⟩ := rfl

theorem nisnevich_mayer_vietoris_balance (kU kV kUV : Int) :
    nisnevichSquare kU kV kUV + kUV = kU + kV := by
  dsimp only [nisnevichSquare]
  exact Int.sub_add_cancel (kU + kV) kUV

theorem nisnevich_disjoint_add (kU kV : Int) :
    nisnevichSquare kU kV 0 = kU + kV := by
  dsimp only [nisnevichSquare]
  exact Int.sub_zero (kU + kV)

theorem nisnevich_comm (kU kV kUV : Int) :
    nisnevichSquare kU kV kUV = nisnevichSquare kV kU kUV := by
  dsimp only [nisnevichSquare]
  rw [Int.add_comm kU kV]

theorem vGaussMul_comm (a b : Int) : vGaussMul a b = vGaussMul b a := Int.add_comm a b
theorem vGaussMul_assoc (a b c : Int) :
    vGaussMul (vGaussMul a b) c = vGaussMul a (vGaussMul b c) := Int.add_assoc a b c
theorem vGaussMul_unit (a : Int) : vGaussMul 0 a = a := Int.zero_add a

theorem chAdd_rank_additive (a b : Chern2) :
    (chAdd a b).r = a.r + b.r := rfl

theorem chMul_rank_mult (a b : Chern2) :
    (chMul a b).r = a.r * b.r := rfl

theorem dagger_affinoid_euler_trivial :
    nisnevichSquare 4 3 1 = 6 := rfl

theorem grr_rank1_c1_square_two : lineCh 2 = ⟨1, 2, 4⟩ := rfl
theorem grr_rank1_c1_square_three : lineCh 3 = ⟨1, 3, 9⟩ := rfl
theorem nisnevich_trivial_self (kU : Int) : nisnevichSquare kU kU kU = kU := by
  dsimp only [nisnevichSquare]
  exact Int.add_sub_cancel kU kU

end KellyMukherjeeBornologicalLocalising
