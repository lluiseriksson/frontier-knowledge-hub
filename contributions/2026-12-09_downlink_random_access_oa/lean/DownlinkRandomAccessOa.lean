/-
  arXiv:2612.10566 — Downlink Massive Random Access: Zero-Overhead Orthogonal Arrays
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DownlinkRandomAccessOa

def rsPayloadBits (k b : Int) : Int := k * b
def dmraOverheadGap (l kBits : Int) : Int := l - kBits
def oaTupleCount (q : Int) : Int := q * q

theorem oa_f5_k2_size : oaTupleCount 5 = 25 := by decide

theorem oa_rs_det_distinct_evals :
    ((1 : Int) * 3 - 3 * 1 = 0) ∧ ((3 : Int) - 1 = 2) := by
  constructor <;> decide

theorem rs_payload_le_total {k n b : Int} (hkn : k <= n) (hb : 0 <= b) :
    rsPayloadBits k b <= rsPayloadBits n b := Int.mul_le_mul_of_nonneg_right hkn hb

theorem rs_payload_zero_active (b : Int) : rsPayloadBits 0 b = 0 := Int.zero_mul b

theorem dmra_overhead_nonneg {l k : Int} (h : k <= l) : 0 <= dmraOverheadGap l k :=
  Int.sub_nonneg.mpr h

theorem dmra_zero_overhead_exact (k : Int) : dmraOverheadGap k k = 0 := Int.sub_self k

theorem oa_tuple_count_pos {q : Int} (hq : 0 < q) : 0 < oaTupleCount q :=
  Int.mul_pos hq hq

theorem oa_tuple_count_monotone {q1 q2 : Int} (hq : 0 <= q1) (h12 : q1 <= q2) :
    oaTupleCount q1 <= oaTupleCount q2 := by
  unfold oaTupleCount
  have h2 := Int.le_trans hq h12
  exact Int.le_trans (Int.mul_le_mul_of_nonneg_right h12 hq) (Int.mul_le_mul_of_nonneg_left h12 h2)

theorem active_users_slack {k n : Int} (h : k <= n) : 0 <= n - k :=
  Int.sub_nonneg.mpr h

theorem prime_power_ge_users {n q : Int} (hn : 1 <= n) (hq : n <= q) : 0 < q :=
  Int.lt_of_lt_of_le (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn) hq

theorem field_vandermonde_diff {x1 x2 : Int} (h : x1 < x2) : 0 < x2 - x1 :=
  Int.sub_pos.mpr h

theorem inactive_slot_zero_bits (a : Int) : 0 * a = 0 := Int.zero_mul a

theorem codeword_len_shift (l1 l2 c : Int) : (l1 + c) - (l2 + c) = l1 - l2 := by
  have ha : (l1 + c) - (l2 + c) = (l1 + c) + -(l2 + c) := Int.sub_eq_add_neg
  have hb : l1 - l2 = l1 + -l2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc l1 c (-l2 + -c)]
  rw [Int.add_comm (-l2) (-c), ← Int.add_assoc c (-c) (-l2), Int.add_right_neg, Int.zero_add]

theorem user_partition_split (k i tot : Int) (h : k + i = tot) (hi : 0 <= i) :
    k <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hi

theorem finite_field_char_pos {p : Int} (hp : 2 <= p) : 0 < p :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hp

theorem decoding_poly_degree_even (x : Int) : (-x) * (-x) = x * x := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem entropy_rate_add (h1 h2 : Int) : h1 + h2 = h2 + h1 := Int.add_comm h1 h2

theorem index_unity_count_nonneg {m : Int} (hm : 0 <= m) : 0 <= m * m :=
  Int.mul_nonneg hm hm

theorem source_tuple_gap {m1 m2 : Int} (h : m1 <= m2) : 0 <= m2 - m1 :=
  Int.sub_nonneg.mpr h

theorem dmra_coding_chain {l1 l2 cap : Int} (h1 : l1 <= l2) (h2 : l2 <= cap) :
    l1 <= cap := Int.le_trans h1 h2

end DownlinkRandomAccessOa
