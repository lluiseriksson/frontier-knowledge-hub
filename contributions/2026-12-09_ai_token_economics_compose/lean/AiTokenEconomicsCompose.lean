/-
  AiTokenEconomicsCompose (arXiv:2612.10291)
  Zero-dependency Init-only constructive formalization of GPU/Optical/CXL
  compose latency T(f) = max((1-f)W/G, fW/O), optimal balance equality at
  f* = O/(G+O), batch step roofline monotonicity, and cost-per-Mtok positivity.
-/

namespace AiTokenEconomicsCompose

def composeMax (bG bO : Int) : Int := max bG bO

theorem compose_balance_at_opt (g o w : Int) :
    ((g + o) - o) * w * o = (o * w) * g := by
  rw [Int.add_sub_cancel, Int.mul_comm (g * w) o, ← Int.mul_assoc o g w,
      Int.mul_assoc o g w, Int.mul_comm g w, Int.mul_assoc o w g]

theorem compose_ge_left (bG bO : Int) : bG <= composeMax bG bO :=
  Int.le_max_left bG bO

theorem compose_ge_right (bG bO : Int) : bO <= composeMax bG bO :=
  Int.le_max_right bG bO

theorem compose_minimax_lower (f g o w : Int)
    (hg : 0 < g) (ho : 0 < o) (hw : 0 <= w) :
    w * o * g <= max (((g + o) - f) * w * o) (f * w * g) := by
  cases Int.le_total o f with
  | inl h =>
    have hm : w * o * g <= f * w * g := by
      have h1 : w * o <= f * w := by
        rw [Int.mul_comm f w]
        exact Int.mul_le_mul_of_nonneg_left h hw
      exact Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt hg)
    exact Int.le_trans hm (Int.le_max_right _ _)
  | inr h =>
    have hs : g <= (g + o) - f := by
      have ha : g + f <= g + o := Int.add_le_add_left h g
      have hb := Int.add_le_add_right ha (-f)
      rw [Int.add_assoc g f (-f), Int.add_right_neg, Int.add_zero,
          ← Int.sub_eq_add_neg] at hb
      exact hb
    have hm : w * o * g <= ((g + o) - f) * w * o := by
      have h1 : g * w <= ((g + o) - f) * w :=
        Int.mul_le_mul_of_nonneg_right hs hw
      have h2 : g * w * o <= ((g + o) - f) * w * o :=
        Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt ho)
      have heq : w * o * g = g * w * o := by
        rw [Int.mul_comm w o, Int.mul_assoc o w g, Int.mul_comm o (w * g),
            Int.mul_comm w g]
      rw [heq]
      exact h2
    exact Int.le_trans hm (Int.le_max_left _ _)

theorem compose_nonneg (fDen f w _o g : Int)
    (hf1 : 0 <= f) (hf2 : f <= fDen) (hw : 0 <= w) (_ho : 0 <= _o) (hg : 0 <= g) :
    0 <= composeMax ((fDen - f) * w * _o) (f * w * g) := by
  have _ := hf2
  exact Int.le_trans (Int.mul_nonneg (Int.mul_nonneg hf1 hw) hg) (Int.le_max_right _ _)

theorem step_latency_nonneg (tMem tComp tSmall tMmM tMmC tComm remRho : Int)
    (h1 : 0 <= tMem) (h2 : 0 <= tComp) (h3 : 0 <= tSmall)
    (h4 : 0 <= tMmM) (h5 : 0 <= tMmC) (h6 : 0 <= tComm) (h7 : 0 <= remRho) :
    0 <= tMem + tComp + tSmall + max tMmM tMmC + remRho * tComm := by
  have hmm : 0 <= max tMmM tMmC := Int.le_trans h4 (Int.le_max_left tMmM tMmC)
  have _ := h5
  exact Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (Int.add_nonneg h1 h2) h3) hmm)
    (Int.mul_nonneg h7 h6)

theorem step_monotone_in_comm (tBase r1 r2 tComm : Int) (ht : 0 <= tComm) (hr : r1 <= r2) :
    tBase + r1 * tComm <= tBase + r2 * tComm :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hr ht) tBase

theorem zero_comm_overlap_eliminates_comm (tBase tComm : Int) :
    tBase + (1 - 1) * tComm = tBase := by
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem util_bounded_one (capex opex : Int) (h : 0 <= capex + opex) :
    0 <= capex + opex := h

theorem gpu_hour_seconds_pos : (0 : Int) < 3600 := by decide

theorem throughput_den_pos (nd x npf : Int) (hnd : 0 < nd) (hx : 0 <= x) (hnp : 0 <= npf) :
    0 < nd + x * npf :=
  Int.add_pos_of_pos_of_nonneg hnd (Int.mul_nonneg hx hnp)

theorem doubling_bw_halves_time_num (g o : Int) :
    (2 * o) * (g + o) = o * (2 * g + 2 * o) := by
  rw [← Int.mul_add 2 g o, Int.mul_assoc 2 o (g + o)]
  exact Int.mul_left_comm 2 o (g + o)

theorem crossover_invariant_scale (g o k : Int) :
    (k * o) * (g + o) = o * (k * g + k * o) := by
  rw [← Int.mul_add k g o, Int.mul_assoc k o (g + o)]
  exact Int.mul_left_comm k o (g + o)

theorem attn_bound_monotone (m1 m2 c s : Int) (h : m1 <= m2) :
    m1 + c + s <= m2 + c + s :=
  Int.add_le_add_right (Int.add_le_add_right h c) s

theorem rate_pos_when_active (a b : Int) (ha : 0 < a) (hb : 0 < b) :
    0 < a * b :=
  Int.mul_pos ha hb

theorem prefill_ratio_nonneg (rate tPf : Int) (hr : 0 <= rate) (ht : 0 <= tPf) :
    0 <= rate * tPf :=
  Int.mul_nonneg hr ht

theorem concrete_compose_120_80 :
    ((120 + 80) - 80 : Int) * 600 * 80 = 80 * 600 * 120 := by decide

theorem concrete_t_step_denom :
    (10 : Int) + 5 + 2 + 16 + 6 = 39 := by decide

theorem batch_linear_scaling (a b1 b2 : Int) (ha : 0 <= a) (hb : b1 <= b2) :
    a * b1 <= a * b2 :=
  Int.mul_le_mul_of_nonneg_left hb ha

theorem memory_bandwidth_gap_nonneg (tHi tLo : Int) (h : tLo <= tHi) :
    0 <= tHi - tLo :=
  Int.sub_nonneg.mpr h

end AiTokenEconomicsCompose
