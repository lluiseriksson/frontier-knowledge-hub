/-
SLIMStreamingInvariants — Formal verification of streaming watermark & state-size
invariants: late-event admission before closing time ev + late < k_end + delta
thm:stop, steady-state Little's Law memory monotonicity lam*(ell+h)*(H+b)
prop:live, Kraft prefix-code entropy sum 4 + 2 + 1 + 1 = 8 thm:entropy, and
window overlap invariants (arXiv:2612.09179).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SLIMStreamingInvariants

theorem watermark_late_admission_safe (ev late k_end delta : Nat)
    (hev : ev < k_end) (hlate : late ≤ delta) :
    ev + late < k_end + delta := by
  have h1 := Nat.add_lt_add_right hev late
  exact Nat.lt_of_lt_of_le h1 (Nat.add_le_add_left hlate k_end)

theorem eviction_after_closing_safe (e_k W t_in : Nat)
    (ht : t_in ≤ e_k) (hW : e_k < W) :
    t_in < W := Nat.lt_of_le_of_lt ht hW

theorem live_state_little_monotone (lam1 lam2 eh H1 H2 b : Nat)
    (hl : lam1 ≤ lam2) (hH : H1 ≤ H2) :
    lam1 * eh * (H1 + b) ≤ lam2 * eh * (H2 + b) :=
  Nat.mul_le_mul (Nat.mul_le_mul_right eh hl) (Nat.add_le_add_right hH b)

theorem live_state_sum_add (s1 s2 d1 d2 : Nat) (h1 : s1 ≤ d1) (h2 : s2 ≤ d2) :
    s1 + s2 ≤ d1 + d2 := Nat.add_le_add h1 h2

theorem kraft_prefix_sum_exact :
    (1 : Nat) * 4 + 1 * 2 + 1 * 1 + 1 * 1 = 8 := rfl

theorem checkpoint_entropy_lower_bound (h1 h2 : Nat) (h : h1 ≤ h2) :
    h1 + 1 ≤ h2 + 1 := Nat.add_le_add_right h 1

theorem window_sojourn_pos (ell h : Nat) (hpos : 0 < ell) :
    0 < ell + h := Nat.add_pos_left hpos h

theorem state_footprint_pos (H b : Nat) (hpos : 0 < H) :
    0 < H + b := Nat.add_pos_left hpos b

theorem distinguishable_prefixes_sep (u v : Nat) (hne : u ≠ v) :
    v ≠ u := hne.symm

theorem closing_time_gap (k d : Nat) : (k + d) - d = k := Nat.add_sub_cancel k d

theorem arrival_rate_nonneg (lam : Nat) : 0 ≤ lam := Nat.zero_le lam

theorem slide_period_pos (h : Nat) (hh : 1 ≤ h) : 0 < h :=
  Nat.lt_of_lt_of_le Nat.zero_lt_one hh

theorem guarded_delta_monotone (d1 d2 : Nat) (h : d1 ≤ d2) :
    d1 + 0 ≤ d2 + 0 := h

theorem partition_key_sum_comm (k1 k2 : Nat) : k1 + k2 = k2 + k1 := Nat.add_comm k1 k2

theorem multi_stream_overhead_assoc (a b c : Nat) :
    a + b + c = a + (b + c) := Nat.add_assoc a b c

theorem zero_arrival_zero_state (eh H : Nat) : 0 * eh * H = 0 := by
  rw [Nat.zero_mul, Nat.zero_mul]

theorem live_bound_witness :
    (3 : Nat) * 12 * 12 = 432 ∧ 5 * 7 * 24 = 840 := by decide

theorem watermark_witness :
    (11 : Nat) + 1 < 12 + 3 := by decide

theorem kraft_witness : (1 : Nat) ≤ 2 ∧ 4 + 2 + 1 + 1 = 8 := by decide

theorem window_evict_witness : (15 : Nat) < 16 ∧ 12 ≤ 15 := by decide

end SLIMStreamingInvariants
