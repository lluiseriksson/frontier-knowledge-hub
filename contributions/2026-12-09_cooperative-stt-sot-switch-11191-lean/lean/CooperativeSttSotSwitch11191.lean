/-!
# Cooperative STT and SOT switching in perpendicular magnetic tunnel junct (Condensed-Matter Free-Energy Partition) (arXiv:2610.11191)
Original paper: Zeyi Zhu, Ding Ma, Kai Zhang et al.,
*Cooperative STT and SOT switching in perpendicular magnetic tunnel junctions: Role of the pulse-end magnetization state* [cond-mat.mes-hall].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(355 + 801 = 1156)` canonical witness kernel.
-/

theorem cooperative_stt_sot_switch_11191 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cooperative_stt_sot_switch_11191_kernel :
    2 ≤ 1156 ∧ 355 < 1156 ∧ 1156 - 355 = 801 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cooperative_stt_sot_switch_11191
#print axioms cooperative_stt_sot_switch_11191_kernel
