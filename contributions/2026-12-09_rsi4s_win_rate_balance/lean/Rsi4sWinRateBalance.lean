/-
  arXiv:2612.10785 — RSI4S-Bench Pairwise Win-Rate Balance & Self-Improvement Gains
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace Rsi4sWinRateBalance

def pairInd (a b : Bool) : Int :=
  match a, b with
  | true, false => 1
  | _, _ => 0

def levelAvg2 (wL3 wL4 : Int) : Int := wL3 + wL4

def iterGain (pFinal pInit : Int) : Int := pFinal - pInit

def benchWinSum (w1 w2 : Int) : Int := w1 + w2

theorem pairInd_nonneg (a b : Bool) : 0 <= pairInd a b := by
  cases a <;> cases b <;> decide

theorem pairInd_le_one (a b : Bool) : pairInd a b <= 1 := by
  cases a <;> cases b <;> decide

theorem pairInd_self_zero (a : Bool) : pairInd a a = 0 := by
  cases a <;> rfl

theorem pairInd_antisymm_sum (a b : Bool) : pairInd a b + pairInd b a <= 1 := by
  cases a <;> cases b <;> decide

theorem pairInd_strict_sum : pairInd true false + pairInd false true = 1 := rfl

theorem pairInd_decisive_symm (a b : Bool) (h : (a != b) = true) : pairInd a b + pairInd b a = 1 := by
  cases a <;> cases b
  · cases h
  · rfl
  · rfl
  · cases h

theorem levelAvg2_comm (w3 w4 : Int) : levelAvg2 w3 w4 = levelAvg2 w4 w3 := Int.add_comm w3 w4

theorem levelAvg2_nonneg {w3 w4 : Int} (h3 : 0 <= w3) (h4 : 0 <= w4) : 0 <= levelAvg2 w3 w4 :=
  Int.add_nonneg h3 h4

theorem levelAvg2_bounds {lo hi w3 w4 : Int} (h3l : lo <= w3) (h4l : lo <= w4) (h3h : w3 <= hi) (h4h : w4 <= hi) :
    2 * lo <= levelAvg2 w3 w4 /\ levelAvg2 w3 w4 <= 2 * hi := by
  unfold levelAvg2
  rw [Int.two_mul lo, Int.two_mul hi]
  exact ⟨Int.add_le_add h3l h4l, Int.add_le_add h3h h4h⟩

theorem levelAvg2_ge_twice_l3 {w3 w4 : Int} (h : w3 <= w4) : 2 * w3 <= levelAvg2 w3 w4 := by
  unfold levelAvg2
  rw [Int.two_mul w3]
  exact Int.add_le_add_left h w3

theorem levelAvg2_le_twice_l4 {w3 w4 : Int} (h : w3 <= w4) : levelAvg2 w3 w4 <= 2 * w4 := by
  unfold levelAvg2
  rw [Int.two_mul w4]
  exact Int.add_le_add_right h w4

theorem levelAvg2_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    levelAvg2 a1 b1 <= levelAvg2 a2 b2 := Int.add_le_add ha hb

theorem iterGain_telescope (p0 p1 p2 : Int) :
    iterGain p2 p0 = iterGain p2 p1 + iterGain p1 p0 := by
  unfold iterGain
  rw [@Int.sub_eq_add_neg p2 p0, @Int.sub_eq_add_neg p2 p1, @Int.sub_eq_add_neg p1 p0]
  rw [Int.add_assoc p2 (-p1) (p1 + -p0), <- Int.add_assoc (-p1) p1 (-p0), Int.add_left_neg, Int.zero_add]

theorem iterGain_nonneg_of_improve {pInit pFinal : Int} (h : pInit <= pFinal) :
    0 <= iterGain pFinal pInit := Int.sub_nonneg_of_le h

theorem iterGain_pos_of_strict {pInit pFinal : Int} (h : pInit < pFinal) :
    0 < iterGain pFinal pInit := Int.sub_pos.mpr h

theorem iterGain_zero_self (p : Int) : iterGain p p = 0 := Int.sub_self p

theorem iterGain_mono_final {p0 a1 a2 : Int} (ha : a1 <= a2) :
    iterGain a1 p0 <= iterGain a2 p0 := Int.sub_le_sub_right ha p0

theorem benchWinSum_nonneg {w1 w2 : Int} (h1 : 0 <= w1) (h2 : 0 <= w2) : 0 <= benchWinSum w1 w2 :=
  Int.add_nonneg h1 h2

theorem benchWinSum_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    benchWinSum a1 b1 <= benchWinSum a2 b2 := Int.add_le_add ha hb

theorem benchWinSum_zero_sum_symm (w1 : Int) : benchWinSum w1 (-w1) = 0 :=
  Int.add_right_neg w1

end Rsi4sWinRateBalance
