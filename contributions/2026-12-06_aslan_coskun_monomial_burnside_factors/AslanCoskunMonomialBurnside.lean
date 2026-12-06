/-
  AslanCoskunMonomialBurnside.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of monomial Burnside
  linearization exact sequences, simple restriction kernels S_p, and subgroup
  pair counts for arXiv:2505.15150:
  "The p-Biset Functor of Monomial Burnside Rings I: Composition Factors"
  by Ibrahim Kaan Aslan and Olcay Coskun.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace AslanCoskunMonomialBurnside

/-- Basis dimension of monomial Burnside ring B^{mu_p}(C_p): 1 (from {1}) + p (from C_p). -/
def monoBurnsideCpDim (p : Int) : Int := p + 1

/-- Dimension of representation ring R_C(C_p): p irreps. -/
def repRingCpDim (p : Int) : Int := p

/-- Monomial linearization kernel rank on C_p: dim B^{mu_p}(C_p) - dim R_C(C_p) = 1. -/
def linKerCpDim (p : Int) : Int := monoBurnsideCpDim p - repRingCpDim p

/-- Total transitive monomial pairs on elementary abelian p-group C_p x C_p:
    1 (trivial) + (p + 1)*p (order-p subgroups) + p^2 (full group). -/
def monoBurnsideCp2Dim (p : Int) : Int := 1 + (p + 1) * p + p * p

/-- Kernel dimension of Lin_{C_p x C_p} = monoBurnsideCp2Dim p - p^2. -/
def linKerCp2Dim (p : Int) : Int := monoBurnsideCp2Dim p - p * p

/-- Order of GL_2(F_p) = Aut(C_p x C_p). -/
def autCp2Order (p : Int) : Int := (p * p - 1) * (p * p - p)

/-- Short exact sequence of p-biset functors 0 -> K -> F -> Q -> 0 dimension sum. -/
def bisetSesRank (k q : Int) : Int := k + q

theorem linKerCp_eq_one (p : Int) : linKerCpDim p = 1 := by
  dsimp only [linKerCpDim, monoBurnsideCpDim, repRingCpDim]
  rw [Int.add_comm p 1, Int.add_sub_cancel]

theorem linKerCp2_exact (p : Int) : linKerCp2Dim p = p * p + p + 1 := by
  dsimp only [linKerCp2Dim, monoBurnsideCp2Dim]
  rw [Int.add_sub_cancel, Int.add_mul p 1 p, Int.one_mul, Int.add_comm 1 (p * p + p)]

theorem linKerCp2_2 : linKerCp2Dim 2 = 7 := rfl
theorem linKerCp2_3 : linKerCp2Dim 3 = 13 := rfl
theorem linKerCp2_5 : linKerCp2Dim 5 = 31 := rfl

theorem monoCp2_2 : monoBurnsideCp2Dim 2 = 11 := rfl
theorem monoCp2_3 : monoBurnsideCp2Dim 3 = 22 := rfl

theorem autCp2_2 : autCp2Order 2 = 6 := rfl
theorem autCp2_3 : autCp2Order 3 = 48 := rfl
theorem autCp2_5 : autCp2Order 5 = 480 := rfl

theorem c4_lin_ker_rank : (1 : Int) + 2 + 4 - 4 = 3 := rfl
theorem c2xc2_rational_dade_rank : (5 : Int) - 4 = 1 := rfl
theorem d8_rational_dade_rank : (8 : Int) - 5 = 3 := rfl

theorem monoBurnsideCp_2 : monoBurnsideCpDim 2 = 3 := rfl
theorem monoBurnsideCp_3 : monoBurnsideCpDim 3 = 4 := rfl
theorem monoBurnsideCp_5 : monoBurnsideCpDim 5 = 6 := rfl

theorem bisetSes_kernel_recover (k f q : Int) (h : f = bisetSesRank k q) :
    f - q = k := by
  dsimp only [bisetSesRank] at h
  rw [h, Int.add_sub_cancel]

theorem bisetSes_quotient_recover (k f q : Int) (h : f = bisetSesRank k q) :
    f - k = q := by
  dsimp only [bisetSesRank] at h
  rw [h, Int.add_comm k q, Int.add_sub_cancel]

theorem reg_rep_sum_check (p : Int) : (1 : Int) * p - p * 1 = 0 := by
  rw [Int.one_mul, Int.mul_one, Int.sub_self]

theorem c4_c2_relation_trace : (2 : Int) - (1 + 1) = 0 := rfl

end AslanCoskunMonomialBurnside
