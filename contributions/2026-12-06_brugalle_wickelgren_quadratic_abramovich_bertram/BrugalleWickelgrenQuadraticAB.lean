/-
  Formalization of algebraic structures from Erwan Brugalle & Kirsten Wickelgren,
  "A quadratic Abramovich-Bertram formula" (arXiv:2506.17854).
  Zero external imports, zero sorry, zero non-constructive axioms.
-/

namespace BrugalleWickelgrenQuadraticAB

/-- Finite-field Grothendieck-Witt element represented by (rank, discriminant sign +-1). -/
structure GWFq where
  rk : Int
  disc : Int
  deriving DecidableEq

def gwAdd (x y : GWFq) : GWFq :=
  ⟨x.rk + y.rk, x.disc * y.disc⟩

def gwNeg (x : GWFq) : GWFq :=
  ⟨-x.rk, x.disc⟩

def gwZero : GWFq := ⟨0, 1⟩
def gwOne : GWFq := ⟨1, 1⟩
def gwNonSq : GWFq := ⟨1, -1⟩

/-- Signature-rank pair representing GW(R) = Z x Z. -/
structure GWR where
  rk : Int
  sig : Int
  deriving DecidableEq

def gwrAdd (x y : GWR) : GWR := ⟨x.rk + y.rk, x.sig + y.sig⟩
def gwrMul (x y : GWR) : GWR := ⟨x.rk * y.rk, x.sig * y.sig⟩
def gwrSub (x y : GWR) : GWR := ⟨x.rk - y.rk, x.sig - y.sig⟩

/-- Surgery jump <2> - <2d> in GW(R) indexed by sign sgn(d) = +-1. -/
def surgeryJumpR (sgn2d : Int) : GWR :=
  gwrSub ⟨1, 1⟩ ⟨1, sgn2d⟩

/-- Lorentzian Picard pairing for del Pezzo P^2 blown up at 3 points. -/
def picDot (a0 a1 a2 a3 b0 b1 b2 b3 : Int) : Int :=
  a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3

def picNorm (a0 a1 a2 a3 : Int) : Int :=
  picDot a0 a1 a2 a3 a0 a1 a2 a3

theorem gw_add_comm (x y : GWFq) : gwAdd x y = gwAdd y x := by
  cases x; cases y
  simp [gwAdd, Int.add_comm, Int.mul_comm]

theorem gw_add_assoc (x y z : GWFq) : gwAdd (gwAdd x y) z = gwAdd x (gwAdd y z) := by
  cases x; cases y; cases z
  simp [gwAdd, Int.add_assoc, Int.mul_assoc]

theorem gw_zero_add (x : GWFq) : gwAdd gwZero x = x := by
  cases x
  simp [gwAdd, gwZero, Int.zero_add, Int.one_mul]

theorem gw_nonsq_square_sum : gwAdd gwNonSq gwNonSq = gwAdd gwOne gwOne := by
  decide

theorem gw_neg_rk_cancel (r d : Int) : (gwAdd ⟨r, d⟩ (gwNeg ⟨r, d⟩)).rk = 0 := by
  simp [gwAdd, gwNeg, Int.add_right_neg]

theorem gw_sq_disc_trivial : (gwAdd ⟨1, -1⟩ ⟨1, -1⟩).disc = 1 := by
  decide

theorem gw_twisted_binom_j1 : (gwAdd gwOne gwOne) = ⟨2, 1⟩ := by
  decide

theorem gw_twisted_binom_j2 : gwAdd ⟨3, 1⟩ ⟨3, -1⟩ = ⟨6, -1⟩ := by
  decide

theorem gwr_add_comm (x y : GWR) : gwrAdd x y = gwrAdd y x := by
  cases x; cases y
  simp [gwrAdd, Int.add_comm]

theorem gwr_mul_comm (x y : GWR) : gwrMul x y = gwrMul y x := by
  cases x; cases y
  simp [gwrMul, Int.mul_comm]

theorem gwr_mul_assoc (x y z : GWR) : gwrMul (gwrMul x y) z = gwrMul x (gwrMul y z) := by
  cases x; cases y; cases z
  simp [gwrMul, Int.mul_assoc]

theorem surgery_jump_rk_zero (s : Int) : (surgeryJumpR s).rk = 0 := by
  simp [surgeryJumpR, gwrSub]

theorem surgery_jump_pos_zero : surgeryJumpR 1 = ⟨0, 0⟩ := by
  decide

theorem surgery_jump_neg_two : surgeryJumpR (-1) = ⟨0, 2⟩ := by
  decide

theorem ab_formula_rank_invariant (n1 tail : GWR) (s : Int) :
    (gwrAdd n1 (gwrMul (surgeryJumpR s) tail)).rk = n1.rk := by
  simp [gwrAdd, gwrMul, surgeryJumpR, gwrSub]

theorem ab_formula_positive_d_invariant (n1 tail : GWR) :
    gwrAdd n1 (gwrMul (surgeryJumpR 1) tail) = n1 := by
  cases n1; cases tail
  simp [gwrAdd, gwrMul, surgeryJumpR, gwrSub]

theorem root_gamma_minus_two_std : picNorm 0 1 (-1) 0 = -2 := by
  decide

theorem root_gamma_minus_two_twist : picNorm 1 (-1) (-1) (-1) = -2 := by
  decide

theorem dehn_reflection_involution_concrete :
    let d0 := (4 : Int); let d1 := (-2 : Int); let d2 := (-1 : Int); let d3 := (0 : Int)
    let g0 := (0 : Int); let g1 := (1 : Int); let g2 := (-1 : Int); let g3 := (0 : Int)
    let k1 := picDot d0 d1 d2 d3 g0 g1 g2 g3
    let r0 := d0 + k1 * g0; let r1 := d1 + k1 * g1; let r2 := d2 + k1 * g2; let r3 := d3 + k1 * g3
    let k2 := picDot r0 r1 r2 r3 g0 g1 g2 g3
    (r0 + k2 * g0, r1 + k2 * g1, r2 + k2 * g2, r3 + k2 * g3) = (d0, d1, d2, d3) := by
  decide

theorem dehn_reflection_norm_preserving_concrete :
    let d0 := (5 : Int); let d1 := (-1 : Int); let d2 := (-2 : Int); let d3 := (-2 : Int)
    let g0 := (1 : Int); let g1 := (-1 : Int); let g2 := (-1 : Int); let g3 := (-1 : Int)
    let k := picDot d0 d1 d2 d3 g0 g1 g2 g3
    picNorm (d0 + k * g0) (d1 + k * g1) (d2 + k * g2) (d3 + k * g3) = picNorm d0 d1 d2 d3 := by
  decide

end BrugalleWickelgrenQuadraticAB
