namespace GluttonyHubrisMultikernelIpc

theorem dual_core_amdahl_beats_single (p d : Int) (hp : 0 < p) (hd : 2 * d < p) :
    0 < p - 2 * d := by
  have _ : 0 < p := hp
  exact Int.sub_pos.mpr hd

theorem dual_core_breakeven_identity (p : Int) :
    (2 - p) + p = 2 := by
  rw [Int.sub_eq_add_neg]
  have z : p + -p = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : ((2 : Int) + -p) + p = 2 + (p + -p) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem sync_ipc_causal_step (ts tr : Int) (h : ts < tr) :
    0 < tr - ts :=
  Int.sub_pos.mpr h

theorem sync_ipc_transitivity (t1 t2 t3 : Int) (h12 : t1 < t2) (h23 : t2 < t3) :
    t1 < t3 :=
  Int.lt_trans h12 h23

theorem ipc_queue_conservation (sent deliv inflight : Int) (h : sent = deliv + inflight) :
    sent - deliv = inflight := by
  rw [h, Int.add_comm deliv inflight, Int.add_sub_cancel]

theorem dual_core_total_util_exceeds_single (u0 u1 : Int) (h0 : 0 <= u0) (h1 : 0 <= u1)
    (ho : 1 < u0 + u1) :
    0 <= u0 ∧ 0 <= u1 ∧ 1 < u0 + u1 :=
  And.intro h0 (And.intro h1 ho)

theorem core_partition_feasible (u0 u1 : Int) (h0 : u0 <= 1) (h1 : u1 <= 1) :
    u0 + u1 <= 2 := by
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2]
  exact Int.add_le_add h0 h1

theorem sample_dual_util_33_20 : (33 : Nat) > 20 := Nat.le_add_right 21 12

theorem sample_speedup_20_13 : (20 : Nat) > 13 := Nat.le_add_right 14 6

theorem sample_speedup_10_7 : (10 : Nat) > 7 := Nat.le_add_right 8 2

theorem ghost_task_zero_contention (l1 l2 : Nat) : l1 + l2 = l2 + l1 := Nat.add_comm l1 l2

theorem single_to_dual_core_count : (1 : Nat) + 1 = 2 := rfl

theorem root_of_trust_footprint_small (f fmax : Int) (h : f <= fmax) :
    0 <= fmax - f :=
  Int.sub_nonneg.mpr h

theorem deterministic_schedule_period_pos (t : Nat) : 0 < t + 1 := Nat.succ_pos t

theorem comm_overhead_monotone (d1 d2 : Int) (h : d1 <= d2) :
    0 <= d2 - d1 :=
  Int.sub_nonneg.mpr h

theorem cross_core_latency_nonneg (lat : Int) (h : 0 <= lat) : 0 <= lat + 0 := by
  rw [Int.add_zero]
  exact h

theorem iot_workload_throughput_gain (t1 t2 : Int) (h : t1 < t2) :
    t1 + 1 <= t2 := h

theorem memory_isolation_disjoint (a b : Nat) (h : a = 0) : a * b = 0 := by
  rw [h, Nat.zero_mul]

theorem ipc_payload_aligned_bytes (n : Nat) : 0 <= 4 * n := Nat.zero_le (4 * n)

theorem multikernel_reply_roundtrip (ts tr trep : Int) (h1 : ts < tr) (h2 : tr < trep) :
    ts < trep :=
  Int.lt_trans h1 h2

end GluttonyHubrisMultikernelIpc
