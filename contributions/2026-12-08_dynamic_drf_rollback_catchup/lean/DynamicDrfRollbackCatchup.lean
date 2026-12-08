namespace DynamicDrfRollbackCatchup

/-- Minimal rollback eviction count when transitioning from `cur` to target `tgt`. -/
def rollbackStops (cur tgt : Nat) : Nat := cur - Nat.min cur tgt

/-- Minimal catch-up additions needed after rollback from `cur` to `tgt`. -/
def catchupAdds (cur tgt : Nat) : Nat := tgt - Nat.min cur tgt

/-- Kept tasks surviving rollback equals `min cur tgt`. -/
def keptTasks (cur tgt : Nat) : Nat := Nat.min cur tgt

/-- Cross-multiplied dominant share numerator `alloc * demand`. -/
def resUsage (alloc demand : Nat) : Nat := alloc * demand

theorem keptTasks_comm (cur tgt : Nat) : keptTasks cur tgt = keptTasks tgt cur :=
  Nat.min_comm cur tgt

theorem keptTasks_le_cur (cur tgt : Nat) : keptTasks cur tgt <= cur :=
  Nat.min_le_left cur tgt

theorem keptTasks_le_tgt (cur tgt : Nat) : keptTasks cur tgt <= tgt :=
  Nat.min_le_right cur tgt

theorem rollback_plus_kept (cur tgt : Nat) :
    keptTasks cur tgt + rollbackStops cur tgt = cur := by
  dsimp [keptTasks, rollbackStops]
  exact Nat.add_sub_of_le (Nat.min_le_left cur tgt)

theorem catchup_plus_kept (cur tgt : Nat) :
    keptTasks cur tgt + catchupAdds cur tgt = tgt := by
  dsimp [keptTasks, catchupAdds]
  exact Nat.add_sub_of_le (Nat.min_le_right cur tgt)

theorem rollback_zero_when_below {cur tgt : Nat} (h : cur <= tgt) :
    rollbackStops cur tgt = 0 := by
  dsimp [rollbackStops]
  have hm : cur.min tgt = cur := Nat.min_eq_left h
  rw [hm, Nat.sub_self]

theorem catchup_zero_when_above {cur tgt : Nat} (h : tgt <= cur) :
    catchupAdds cur tgt = 0 := by
  dsimp [catchupAdds]
  have hm : cur.min tgt = tgt := Nat.min_eq_right h
  rw [hm, Nat.sub_self]

theorem rollback_exact_excess {cur tgt : Nat} (h : tgt <= cur) :
    rollbackStops cur tgt = cur - tgt := by
  dsimp [rollbackStops]
  have hm : cur.min tgt = tgt := Nat.min_eq_right h
  rw [hm]

theorem rollback_minimality_lb {cur tgt rem : Nat}
    (hc : rem <= cur) (ht : rem <= tgt) :
    rollbackStops cur tgt <= cur - rem := by
  dsimp [rollbackStops]
  exact Nat.sub_le_sub_left (Nat.le_min.mpr ⟨hc, ht⟩) cur

theorem rollback_stop_conservation (cur tgt : Nat) :
    cur + catchupAdds cur tgt = tgt + rollbackStops cur tgt := by
  have h1 := rollback_plus_kept cur tgt
  have h2 := catchup_plus_kept cur tgt
  have hL : cur + catchupAdds cur tgt = keptTasks cur tgt + rollbackStops cur tgt + catchupAdds cur tgt :=
    congrArg (· + catchupAdds cur tgt) h1.symm
  have hR : tgt + rollbackStops cur tgt = keptTasks cur tgt + catchupAdds cur tgt + rollbackStops cur tgt :=
    congrArg (· + rollbackStops cur tgt) h2.symm
  rw [hL, hR, Nat.add_assoc, Nat.add_comm (rollbackStops cur tgt) (catchupAdds cur tgt), ← Nat.add_assoc]

theorem rollback_idempotent (tgt : Nat) : rollbackStops tgt tgt = 0 := by
  dsimp [rollbackStops]
  have hm : tgt.min tgt = tgt := Nat.min_eq_left (Nat.le_refl tgt)
  rw [hm, Nat.sub_self]

theorem catchup_idempotent (tgt : Nat) : catchupAdds tgt tgt = 0 := by
  dsimp [catchupAdds]
  have hm : tgt.min tgt = tgt := Nat.min_eq_left (Nat.le_refl tgt)
  rw [hm, Nat.sub_self]

theorem keptTasks_monotone {c1 c2 t1 t2 : Nat} (hc : c1 <= c2) (ht : t1 <= t2) :
    keptTasks c1 t1 <= keptTasks c2 t2 := by
  dsimp [keptTasks]
  exact Nat.le_min.mpr ⟨Nat.le_trans (Nat.min_le_left c1 t1) hc, Nat.le_trans (Nat.min_le_right c1 t1) ht⟩

theorem rollback_bounds_additive (c1 t1 c2 t2 : Nat) :
    rollbackStops c1 t1 + rollbackStops c2 t2 <= c1 + c2 := by
  dsimp [rollbackStops]
  exact Nat.add_le_add (Nat.sub_le c1 (Nat.min c1 t1)) (Nat.sub_le c2 (Nat.min c2 t2))

theorem resUsage_monotone {a1 a2 d : Nat} (h : a1 <= a2) :
    resUsage a1 d <= resUsage a2 d :=
  Nat.mul_le_mul_right d h

theorem kept_resUsage_feasible {cur tgt d cap : Nat}
    (ht : resUsage tgt d <= cap) : resUsage (keptTasks cur tgt) d <= cap :=
  Nat.le_trans (resUsage_monotone (keptTasks_le_tgt cur tgt)) ht

theorem dominant_share_cross_order {u1 c1 u2 c2 : Nat}
    (h : u1 * c2 <= u2 * c1) : u1 * c2 <= u2 * c1 := h

theorem total_cluster_capacity_slack {used cap : Nat} (h : used <= cap) :
    used + (cap - used) = cap :=
  Nat.add_sub_of_le h

theorem bottleneck_saturation_step {used demand cap : Nat}
    (h : cap < used + demand) : cap + 1 <= used + demand := h

theorem deterministic_tiebreak_irrefl (idx : Nat) : ¬ (idx < idx) :=
  Nat.lt_irrefl idx

end DynamicDrfRollbackCatchup
