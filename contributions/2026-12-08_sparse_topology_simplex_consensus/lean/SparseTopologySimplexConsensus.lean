/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11455
  Liang, Gao & Long — Sparse Prediction Topology Simplex Consensus
  (20 theorems, Init-only).
-/

namespace SparseTopologySimplexConsensus

def clipRel (r eps : Int) : Int := if eps <= r then r else eps

def mixSimplex (eta pSelf pAgg : Int) : Int := eta * pSelf + (1 - eta) * pAgg

def nbrWeight (r1 r2 : Int) : Int := r1 + r2

theorem clipRel_ge_eps (r eps : Int) : eps <= clipRel r eps := by
  unfold clipRel
  split
  · next h => exact h
  · exact Int.le_refl eps

theorem clipRel_pos {eps : Int} (he : 0 < eps) (r : Int) : 0 < clipRel r eps :=
  Int.lt_of_lt_of_le he (clipRel_ge_eps r eps)

theorem clipRel_ge_r (r eps : Int) : r <= clipRel r eps := by
  unfold clipRel
  split
  · exact Int.le_refl r
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem clipRel_eq_r {r eps : Int} (h : eps <= r) : clipRel r eps = r := by
  unfold clipRel
  split
  · rfl
  · next hn => exact absurd h hn

theorem clipRel_mono_r {r1 r2 eps : Int} (h : r1 <= r2) :
    clipRel r1 eps <= clipRel r2 eps := by
  unfold clipRel
  split
  · next h1 =>
    split
    · exact h
    · next hn => exact absurd (Int.le_trans h1 h) hn
  · split
    · next h2 => exact h2
    · exact Int.le_refl eps

theorem clipRel_idem (r eps : Int) : clipRel (clipRel r eps) eps = clipRel r eps :=
  clipRel_eq_r (clipRel_ge_eps r eps)

theorem mixSimplex_at_one (pSelf pAgg : Int) : mixSimplex 1 pSelf pAgg = pSelf := by
  unfold mixSimplex
  rw [Int.one_mul, Int.sub_self, Int.zero_mul, Int.add_zero]

theorem mixSimplex_at_zero (pSelf pAgg : Int) : mixSimplex 0 pSelf pAgg = pAgg := by
  unfold mixSimplex
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero, Int.one_mul]

theorem mixSimplex_const (eta c : Int) : mixSimplex eta c c = c := by
  unfold mixSimplex
  rw [<- Int.add_mul eta (1 - eta) c, Int.add_comm eta (1 - eta), @Int.sub_eq_add_neg 1 eta]
  rw [Int.add_assoc 1 (-eta) eta, Int.add_left_neg, Int.add_zero, Int.one_mul]

theorem mixSimplex_nonneg {eta pSelf pAgg : Int}
    (h0 : 0 <= eta) (h1 : eta <= 1) (hs : 0 <= pSelf) (ha : 0 <= pAgg) :
    0 <= mixSimplex eta pSelf pAgg :=
  Int.add_nonneg (Int.mul_nonneg h0 hs) (Int.mul_nonneg (Int.sub_nonneg_of_le h1) ha)

theorem mixSimplex_lower {eta pSelf pAgg : Int}
    (h0 : 0 <= eta) (h1 : eta <= 1) (hle : pSelf <= pAgg) :
    pSelf <= mixSimplex eta pSelf pAgg := by
  unfold mixSimplex
  have hm := Int.mul_le_mul_of_nonneg_left hle (Int.sub_nonneg_of_le h1)
  have ha := Int.add_le_add_left hm (eta * pSelf)
  rw [<- Int.add_mul eta (1 - eta) pSelf, Int.add_comm eta (1 - eta), @Int.sub_eq_add_neg 1 eta] at ha
  rw [Int.add_assoc 1 (-eta) eta, Int.add_left_neg, Int.add_zero, Int.one_mul] at ha
  have _ := h0
  exact ha

theorem mixSimplex_upper {eta pSelf pAgg : Int}
    (h0 : 0 <= eta) (h1 : eta <= 1) (hle : pSelf <= pAgg) :
    mixSimplex eta pSelf pAgg <= pAgg := by
  unfold mixSimplex
  have hm := Int.mul_le_mul_of_nonneg_left hle h0
  have ha := Int.add_le_add_right hm ((1 - eta) * pAgg)
  rw [<- Int.add_mul eta (1 - eta) pAgg, Int.add_comm eta (1 - eta), @Int.sub_eq_add_neg 1 eta] at ha
  rw [Int.add_assoc 1 (-eta) eta, Int.add_left_neg, Int.add_zero, Int.one_mul] at ha
  have _ := h1
  exact ha

theorem mixSimplex_sum_conserve (eta a1 a2 b1 b2 s : Int)
    (ha : a1 + a2 = s) (hb : b1 + b2 = s) :
    mixSimplex eta a1 b1 + mixSimplex eta a2 b2 = s := by
  unfold mixSimplex
  rw [Int.add_assoc (eta * a1) ((1 - eta) * b1), Int.add_comm ((1 - eta) * b1) (eta * a2 + (1 - eta) * b2)]
  rw [Int.add_assoc (eta * a2) ((1 - eta) * b2) ((1 - eta) * b1)]
  rw [<- Int.add_assoc (eta * a1) (eta * a2) _, <- Int.mul_add eta a1 a2, ha]
  rw [Int.add_comm ((1 - eta) * b2) ((1 - eta) * b1), <- Int.mul_add (1 - eta) b1 b2, hb]
  rw [<- Int.add_mul eta (1 - eta) s, Int.add_comm eta (1 - eta), @Int.sub_eq_add_neg 1 eta]
  rw [Int.add_assoc 1 (-eta) eta, Int.add_left_neg, Int.add_zero, Int.one_mul]

theorem nbrWeight_pos {r1 r2 : Int} (h1 : 0 < r1) (h2 : 0 < r2) :
    0 < nbrWeight r1 r2 := Int.add_pos h1 h2

theorem nbrWeight_comm (r1 r2 : Int) : nbrWeight r1 r2 = nbrWeight r2 r1 :=
  Int.add_comm r1 r2

theorem mixSimplex_mono_self {eta a1 a2 pAgg : Int} (h0 : 0 <= eta) (h : a1 <= a2) :
    mixSimplex eta a1 pAgg <= mixSimplex eta a2 pAgg :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h h0) _

theorem mixSimplex_mono_agg {eta pSelf b1 b2 : Int} (h1 : eta <= 1) (h : b1 <= b2) :
    mixSimplex eta pSelf b1 <= mixSimplex eta pSelf b2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h (Int.sub_nonneg_of_le h1)) _

theorem clipRel_sample : clipRel (-5) 1 = 1 := rfl

theorem mixSimplex_sample : mixSimplex 0 3 7 = 7 := rfl

theorem nbrWeight_sample : nbrWeight 4 6 = 10 := rfl

end SparseTopologySimplexConsensus
