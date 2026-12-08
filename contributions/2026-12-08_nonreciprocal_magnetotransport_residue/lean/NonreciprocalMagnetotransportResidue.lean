/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11156
  Anwei Zhang — Nonreciprocal Magnetotransport Matsubara Residue Antisymmetry & Tensor Contractions
  (20 theorems, Init-only).
-/

namespace NonreciprocalMagnetotransportResidue

def matsuPair (g0 gr : Int) : Int := g0 * g0 * gr + g0 * gr * gr

def leviAnti (n1 n2 v1 v2 : Int) : Int := n1 * v2 - n2 * v1

theorem matsuPair_factored (g0 gr : Int) : matsuPair g0 gr = g0 * gr * (g0 + gr) := by
  unfold matsuPair
  rw [Int.mul_add (g0 * gr) g0 gr]
  have h1 : g0 * g0 * gr = g0 * gr * g0 := by
    rw [Int.mul_assoc g0 g0 gr, Int.mul_comm g0 (g0 * gr)]
  rw [h1]

theorem matsuPair_antisym_opposite (g0 : Int) : matsuPair g0 (-g0) = 0 := by
  rw [matsuPair_factored, Int.add_right_neg, Int.mul_zero]

theorem matsuPair_symm (g0 gr : Int) : matsuPair g0 gr = matsuPair gr g0 := by
  rw [matsuPair_factored, matsuPair_factored, Int.mul_comm g0 gr, Int.add_comm g0 gr]

theorem matsuPair_odd (g0 gr : Int) : matsuPair (-g0) (-gr) = -(matsuPair g0 gr) := by
  rw [matsuPair_factored, matsuPair_factored, Int.neg_mul_neg, <- @Int.neg_add g0 gr, Int.mul_neg]

theorem matsuPair_scale (k g0 gr : Int) :
    matsuPair (k * g0) (k * gr) = k * k * k * matsuPair g0 gr := by
  rw [matsuPair_factored, matsuPair_factored, <- Int.mul_add k g0 gr]
  have h1 : k * g0 * (k * gr) = k * k * (g0 * gr) := by
    rw [Int.mul_assoc k g0 (k * gr), Int.mul_comm g0 (k * gr), Int.mul_assoc k gr g0, Int.mul_comm gr g0]
    rw [<- Int.mul_assoc k k (g0 * gr)]
  rw [h1, Int.mul_assoc (k * k) (g0 * gr) (k * (g0 + gr)), Int.mul_comm (g0 * gr) (k * (g0 + gr))]
  rw [Int.mul_assoc k (g0 + gr) (g0 * gr), Int.mul_comm (g0 + gr) (g0 * gr)]
  rw [<- Int.mul_assoc (k * k) k (g0 * gr * (g0 + gr))]

theorem matsuPair_zero0 (gr : Int) : matsuPair 0 gr = 0 := by
  rw [matsuPair_factored, Int.zero_mul gr, Int.zero_mul]

theorem matsuPair_zeror (g0 : Int) : matsuPair g0 0 = 0 := by
  rw [matsuPair_factored, Int.mul_zero g0, Int.zero_mul]

theorem matsuPair_diag (g0 : Int) : matsuPair g0 g0 = 2 * (g0 * g0 * g0) := by
  unfold matsuPair
  rw [<- Int.two_mul (g0 * g0 * g0)]

theorem matsuPair_res_cancel (c : Int) : (-c) + c = 0 :=
  Int.add_left_neg c

theorem matsuPair_res_sum_odd (fp d : Int) : -(fp * d) + fp * d = 0 :=
  Int.add_left_neg (fp * d)

theorem leviAnti_self (n1 n2 : Int) : leviAnti n1 n2 n1 n2 = 0 := by
  unfold leviAnti
  rw [Int.mul_comm n2 n1, Int.sub_self]

theorem leviAnti_antisym (n1 n2 v1 v2 : Int) : leviAnti v1 v2 n1 n2 = -(leviAnti n1 n2 v1 v2) := by
  unfold leviAnti
  rw [Int.mul_comm v1 n2, Int.mul_comm v2 n1, <- @Int.neg_sub (n1 * v2) (n2 * v1)]

theorem leviAnti_zero1 (v1 v2 : Int) : leviAnti 0 0 v1 v2 = 0 := by
  unfold leviAnti
  rw [Int.zero_mul v2, Int.zero_mul v1, Int.sub_self]

theorem leviAnti_scale_n (k n1 n2 v1 v2 : Int) :
    leviAnti (k * n1) (k * n2) v1 v2 = k * leviAnti n1 n2 v1 v2 := by
  unfold leviAnti
  rw [Int.mul_assoc k n1 v2, Int.mul_assoc k n2 v1, <- Int.mul_sub k (n1 * v2) (n2 * v1)]

theorem leviAnti_scale_v (k n1 n2 v1 v2 : Int) :
    leviAnti n1 n2 (k * v1) (k * v2) = k * leviAnti n1 n2 v1 v2 := by
  unfold leviAnti
  rw [<- Int.mul_assoc n1 k v2, Int.mul_comm n1 k, Int.mul_assoc k n1 v2]
  rw [<- Int.mul_assoc n2 k v1, Int.mul_comm n2 k, Int.mul_assoc k n2 v1]
  rw [<- Int.mul_sub k (n1 * v2) (n2 * v1)]

theorem leviAnti_add_n (a1 a2 b1 b2 v1 v2 : Int) :
    leviAnti (a1 + b1) (a2 + b2) v1 v2 = leviAnti a1 a2 v1 v2 + leviAnti b1 b2 v1 v2 := by
  unfold leviAnti
  rw [Int.add_mul a1 b1 v2, Int.add_mul a2 b2 v1]
  rw [@Int.sub_eq_add_neg (a1 * v2 + b1 * v2) (a2 * v1 + b2 * v1), @Int.neg_add (a2 * v1) (b2 * v1)]
  rw [@Int.sub_eq_add_neg (a1 * v2) (a2 * v1), @Int.sub_eq_add_neg (b1 * v2) (b2 * v1)]
  rw [Int.add_assoc (a1 * v2) (b1 * v2) (-(a2 * v1) + -(b2 * v1))]
  rw [Int.add_comm (b1 * v2) (-(a2 * v1) + -(b2 * v1)), Int.add_assoc (-(a2 * v1)) (-(b2 * v1)) (b1 * v2)]
  rw [<- Int.add_assoc (a1 * v2) (-(a2 * v1)) (-(b2 * v1) + b1 * v2), Int.add_comm (-(b2 * v1)) (b1 * v2)]

theorem matsuPair_sample : matsuPair 2 3 = 30 := rfl

theorem matsuPair_zero_sample : matsuPair 4 (-4) = 0 := rfl

theorem leviAnti_sample : leviAnti 3 4 1 2 = 2 := rfl

theorem leviAnti_orth_sample : leviAnti 5 2 5 2 = 0 := rfl

end NonreciprocalMagnetotransportResidue
