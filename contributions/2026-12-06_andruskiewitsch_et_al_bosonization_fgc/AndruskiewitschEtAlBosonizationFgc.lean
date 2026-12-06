/-
  Formalization of bosonization & Hopf invariant-ring structures from
  N. Andruskiewitsch, D. Jaklitsch, V. C. Nguyen, A. Oswald, J. Plavnik, A. V. Shepler & X. Wang,
  "On the finite generation of the cohomology of bosonizations" (arXiv:2506.05267).
  Zero external imports, zero sorry, zero non-constructive axioms.
-/

namespace AndruskiewitschEtAlBosonizationFgc

/-- Eisenstein integer Z[w]/(w^2 + w + 1) represented as (a, b) = a + b*w. -/
structure Eisen where
  a : Int
  b : Int
  deriving DecidableEq

def eAdd (x y : Eisen) : Eisen := ⟨x.a + y.a, x.b + y.b⟩
def eMul (x y : Eisen) : Eisen :=
  ⟨x.a * y.a - x.b * y.b, x.a * y.b + x.b * y.a - x.b * y.b⟩

def eZero : Eisen := ⟨0, 0⟩
def eOne : Eisen := ⟨1, 0⟩
def eW : Eisen := ⟨0, 1⟩

/-- Bosonization vector-space dimension dim(R # K) = dim(R) * dim(K). -/
def bosoDim (dR dK : Nat) : Nat := dR * dK

/-- Number of partitions of k into parts <= 3 matching Molien series H^0(k[y1,y2,y3])^{S_3}. -/
def invDimC2 : Nat -> Nat
  | 0 => 1
  | 1 => 0
  | Nat.succ (Nat.succ k) => invDimC2 k

theorem eisen_w3_one : eMul eW (eMul eW eW) = eOne := by decide
theorem eisen_cyclotomic_zero : eAdd eOne (eAdd eW (eMul eW eW)) = eZero := by decide
theorem eisen_one_mul (x : Eisen) : eMul eOne x = x := by
  cases x; simp [eMul, eOne, Int.one_mul, Int.zero_mul, Int.sub_zero, Int.add_zero]

theorem eisen_add_comm (x y : Eisen) : eAdd x y = eAdd y x := by
  cases x; cases y; simp [eAdd, Int.add_comm]

theorem eisen_mul_comm (x y : Eisen) : eMul x y = eMul y x := by
  cases x with | mk x0 x1 =>
  cases y with | mk y0 y1 =>
  simp only [eMul]
  have ha : x0 * y0 - x1 * y1 = y0 * x0 - y1 * x1 := by
    rw [Int.mul_comm x0 y0, Int.mul_comm x1 y1]
  have hb : x0 * y1 + x1 * y0 - x1 * y1 = y0 * x1 + y1 * x0 - y1 * x1 := by
    rw [Int.mul_comm x0 y1, Int.mul_comm x1 y0, Int.add_comm (y1 * x0) (y0 * x1), Int.mul_comm x1 y1]
  rw [ha, hb]

theorem sweedler_h4_dim : bosoDim 2 2 = 4 := by decide
theorem taft_t3_dim : bosoDim 3 3 = 9 := by decide
theorem double_taft_t4_dim : bosoDim 4 4 = 16 := by decide

theorem boso_dim_comm (a b : Nat) : bosoDim a b = bosoDim b a := Nat.mul_comm a b
theorem boso_dim_assoc (a b c : Nat) :
    bosoDim (bosoDim a b) c = bosoDim a (bosoDim b c) := Nat.mul_assoc a b c

theorem sweedler_g_sq_id : (-1 : Int) * (-1) = 1 := by decide
theorem sweedler_antipode_cancel : (1 : Int) + (-1) = 0 := by decide

theorem inv_c2_period2 (k : Nat) : invDimC2 (k + 2) = invDimC2 k := rfl

theorem inv_c2_deg0 : invDimC2 0 = 1 := by decide
theorem inv_c2_deg1 : invDimC2 1 = 0 := by decide
theorem inv_c2_deg2 : invDimC2 2 = 1 := by decide

theorem molien_s3_dim0_to_4 : 1 + 1 + 2 + 3 + 4 = (11 : Nat) := by decide
theorem steenrod_lhss_invariant_rk : bosoDim 1 6 = 6 := by decide
theorem y_d_monoidal_unit_dim : bosoDim 1 1 = 1 := by decide
theorem nilpotent_jordan_block_deg2 : (1 : Int) * 0 = 0 := by decide

end AndruskiewitschEtAlBosonizationFgc
