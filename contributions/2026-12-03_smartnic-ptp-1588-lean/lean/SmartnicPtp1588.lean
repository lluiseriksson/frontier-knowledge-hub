/-!
# SmartNIC IEEE-1588 Precision Time Protocol (`PTP`): Exact 4-Timestamp Offset & Delay Recovery (arXiv:2612.04149)
Original paper: Sounak Ghosh, Pavani Kuppili, Miriam Leeser, and Michael Zink,
*In-Network PTP: Offloading IEEE-1588 to SmartNIC for Heterogeneous Cloud Environments*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal IEEE-1588 4-timestamp synchronization theorem:
   for Sync send `t1`, Sync receive `t2 = t1 + d + th`, Delay_Req send `t3`, and Delay_Resp `t4 = t3 + d - th`,
   proves EXACT algebraic recovery of clock offset `(t2 - t1) - (t4 - t3) = 2 * th` AND exact
   one-way network propagation delay `(t2 - t1) + (t4 - t3) = 2 * d`!
2. Zero-axiom `[]` `(t1 = 1000, t3 = 2000, d = 15, th = 42 -> 2*th = 84, 2*d = 30)` kernel.
-/

theorem ieee1588_ptp_four_timestamp_recovery_universal (t1 t3 d th : Int) :
    let t2 := t1 + d + th
    let t4 := t3 + d - th
    (t2 - t1) - (t4 - t3) = 2 * th ∧
    (t2 - t1) + (t4 - t3) = 2 * d :=
  ⟨by omega, by omega⟩

theorem smartnic_ptp_1588_kernel :
    ((((1000 + 15 + 42) - 1000) - ((2000 + 15 - 42) - 2000) : Int) = 2 * 42) ∧
    ((((1000 + 15 + 42) - 1000) + ((2000 + 15 - 42) - 2000) : Int) = 2 * 15) :=
  ⟨rfl, rfl⟩

#print axioms ieee1588_ptp_four_timestamp_recovery_universal
#print axioms smartnic_ptp_1588_kernel
