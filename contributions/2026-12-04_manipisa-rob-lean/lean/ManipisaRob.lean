/-!
# ManipISA Robot-Action ISA Token-Compression Cost Bound (arXiv:2612.05002)
Original paper: Lei Ye, Xin Li, Annan Wang, Zunhan Wang, Lei Yang, Ziying Song, Jingyang Hu, Xiaotian Chen, Kehua Yang, Chau Yuen, Jie Xiong, Hongbo Jiang,
*Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Action-ISA Token Savings proving encoding a trajectory with `tIsa` macro-ISA tokens instead of `tRaw = tIsa + tSave` low-level tokens (`1 <= tSave`) across `nEp >= 1` episodes strictly reduces inference cost `nEp * tIsa < nEp * tRaw`:
2. Zero-axiom `[]` `(tIsa = 12, tSave = 36, tRaw = 48, nEp = 10)` ManipISA kernel.
-/

theorem manipisa_rob (tIsa tSave tRaw nEp : Nat)
    (hComp : tIsa + tSave = tRaw) (hSav : 1 ≤ tSave) (hE : 1 ≤ nEp) :
    tIsa < tRaw ∧ nEp * tIsa < nEp * tRaw := by
  have hLt : tIsa < tRaw := by omega
  have hMul : nEp * tIsa < nEp * tRaw := Nat.mul_lt_mul_of_pos_left hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem manipisa_kernel : 12 + 36 = 48 ∧ 10 * 12 < 10 * 48 := by
  exact ⟨rfl, by decide⟩

#print axioms manipisa_rob
#print axioms manipisa_kernel
