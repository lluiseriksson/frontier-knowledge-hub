/-
  arXiv:2612.10922 — PR-Agent Masked Prototype Enclosure & Prompt Label Partition
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PrAgentMaskedPrototype

def protoNum2 (m1 m2 f1 f2 : Int) : Int := m1 * f1 + m2 * f2

def protoDen2 (m1 m2 : Int) : Int := m1 + m2

def negLabel (y : Int) : Int := 1 - y

def binaryDefect (y : Int) : Int := y * (1 - y)

def jaccardNum (tp fp fn : Int) : Int := tp + fp + fn

theorem protoNum2_ge_min {lo m1 m2 f1 f2 : Int}
    (hm1 : 0 <= m1) (hm2 : 0 <= m2) (h1 : lo <= f1) (h2 : lo <= f2) :
    protoDen2 m1 m2 * lo <= protoNum2 m1 m2 f1 f2 := by
  unfold protoDen2 protoNum2
  rw [Int.add_mul m1 m2 lo]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hm1) (Int.mul_le_mul_of_nonneg_left h2 hm2)

theorem protoNum2_le_max {hi m1 m2 f1 f2 : Int}
    (hm1 : 0 <= m1) (hm2 : 0 <= m2) (h1 : f1 <= hi) (h2 : f2 <= hi) :
    protoNum2 m1 m2 f1 f2 <= protoDen2 m1 m2 * hi := by
  unfold protoDen2 protoNum2
  rw [Int.add_mul m1 m2 hi]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hm1) (Int.mul_le_mul_of_nonneg_left h2 hm2)

theorem protoNum2_const (m1 m2 f : Int) : protoNum2 m1 m2 f f = protoDen2 m1 m2 * f := by
  unfold protoNum2 protoDen2
  rw [<- Int.add_mul m1 m2 f]

theorem protoNum2_shift (m1 m2 f1 f2 c : Int) :
    protoNum2 m1 m2 (f1 + c) (f2 + c) = protoNum2 m1 m2 f1 f2 + protoDen2 m1 m2 * c := by
  unfold protoNum2 protoDen2
  rw [Int.mul_add m1 f1 c, Int.mul_add m2 f2 c, Int.add_mul m1 m2 c]
  rw [Int.add_assoc (m1 * f1) (m1 * c) (m2 * f2 + m2 * c)]
  rw [Int.add_comm (m1 * c) (m2 * f2 + m2 * c), Int.add_assoc (m2 * f2) (m2 * c) (m1 * c)]
  rw [Int.add_comm (m2 * c) (m1 * c), <- Int.add_assoc (m1 * f1) (m2 * f2) (m1 * c + m2 * c)]

theorem protoNum2_scale_feat (k m1 m2 f1 f2 : Int) :
    protoNum2 m1 m2 (k * f1) (k * f2) = k * protoNum2 m1 m2 f1 f2 := by
  unfold protoNum2
  rw [<- Int.mul_assoc m1 k f1, Int.mul_comm m1 k, Int.mul_assoc k m1 f1]
  rw [<- Int.mul_assoc m2 k f2, Int.mul_comm m2 k, Int.mul_assoc k m2 f2]
  rw [<- Int.mul_add k (m1 * f1) (m2 * f2)]

theorem protoNum2_zero_first (m2 f1 f2 : Int) : protoNum2 0 m2 f1 f2 = m2 * f2 := by
  unfold protoNum2
  rw [Int.zero_mul, Int.zero_add]

theorem protoNum2_zero_second (m1 f1 f2 : Int) : protoNum2 m1 0 f1 f2 = m1 * f1 := by
  unfold protoNum2
  rw [Int.zero_mul, Int.add_zero]

theorem protoDen2_pos_of_unit {m1 m2 : Int} (hne : 1 <= m1 + m2) :
    0 < protoDen2 m1 m2 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hne

theorem label_partition (y : Int) : y + negLabel y = 1 := by
  unfold negLabel
  rw [@Int.sub_eq_add_neg 1 y, Int.add_comm 1 (-y), <- Int.add_assoc y (-y) 1]
  rw [Int.add_right_neg, Int.zero_add]

theorem label_pair_partition (y1 y2 : Int) :
    (y1 + y2) + (negLabel y1 + negLabel y2) = 2 := by
  rw [Int.add_assoc y1 y2 (negLabel y1 + negLabel y2), Int.add_comm y2 (negLabel y1 + negLabel y2)]
  rw [Int.add_assoc (negLabel y1) (negLabel y2) y2, Int.add_comm (negLabel y2) y2]
  rw [label_partition y2, Int.add_comm (negLabel y1) 1, <- Int.add_assoc y1 1 (negLabel y1)]
  rw [Int.add_comm y1 1, Int.add_assoc 1 y1 (negLabel y1), label_partition y1]; rfl

theorem binaryDefect_zero_pos : binaryDefect 1 = 0 := by
  unfold binaryDefect
  rw [Int.sub_self, Int.mul_zero]

theorem binaryDefect_zero_neg : binaryDefect 0 = 0 := by
  unfold binaryDefect
  rw [Int.zero_mul]

theorem binaryDefect_symm (y : Int) : binaryDefect (1 - y) = binaryDefect y := by
  unfold binaryDefect
  have hs : 1 - (1 - y) = y := by
    rw [@Int.sub_eq_add_neg 1 (1 - y), @Int.sub_eq_add_neg 1 y, @Int.neg_add 1 (-y), Int.neg_neg]
    rw [<- Int.add_assoc 1 (-1) y, Int.add_right_neg, Int.zero_add]
  rw [hs, Int.mul_comm (1 - y) y]

theorem binaryDefect_nonneg {y : Int} (h0 : 0 <= y) (h1 : y <= 1) : 0 <= binaryDefect y :=
  Int.mul_nonneg h0 (Int.sub_nonneg_of_le h1)

theorem negLabel_in_unit {y : Int} (h0 : 0 <= y) (h1 : y <= 1) :
    0 <= negLabel y /\ negLabel y <= 1 := by
  unfold negLabel
  constructor
  · exact Int.sub_nonneg_of_le h1
  · have hn := Int.add_le_add_left (Int.neg_le_neg h0) 1
    rw [Int.neg_zero, Int.add_zero] at hn
    exact hn

theorem jaccard_tp_le_union {tp fp fn : Int} (hfp : 0 <= fp) (hfn : 0 <= fn) :
    tp <= jaccardNum tp fp fn := by
  unfold jaccardNum
  have h1 := Int.add_le_add_left (Int.add_nonneg hfp hfn) tp
  rw [Int.add_zero, <- Int.add_assoc tp fp fn] at h1
  exact h1

theorem jaccardNum_nonneg {tp fp fn : Int} (htp : 0 <= tp) (hfp : 0 <= fp) (hfn : 0 <= fn) :
    0 <= jaccardNum tp fp fn :=
  Int.add_nonneg (Int.add_nonneg htp hfp) hfn

theorem jaccard_exact_match (tp : Int) : jaccardNum tp 0 0 = tp := by
  unfold jaccardNum
  rw [Int.add_zero, Int.add_zero]

theorem jaccardNum_mono_tp {t1 t2 fp fn : Int} (h : t1 <= t2) :
    jaccardNum t1 fp fn <= jaccardNum t2 fp fn := by
  unfold jaccardNum
  exact Int.add_le_add_right (Int.add_le_add_right h fp) fn

theorem jaccardNum_comm_err (tp fp fn : Int) :
    jaccardNum tp fn fp = jaccardNum tp fp fn := by
  unfold jaccardNum
  rw [Int.add_assoc tp fn fp, Int.add_comm fn fp, <- Int.add_assoc tp fp fn]

end PrAgentMaskedPrototype
