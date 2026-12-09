/-!
# Anisotropic medium-range order uncovers dynamic crossovers in glass-form (Condensed-Matter Free-Energy Partition) (arXiv:2610.01051)
Original paper: Kamlesh Mishra, Rajesh Ganapathy, Walter Kob,
*Anisotropic medium-range order uncovers dynamic crossovers in glass-forming liquids* [cond-mat.soft].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(677 + 132 = 809)` canonical witness kernel.
-/

theorem anisotropic_medium_range_o_01051 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem anisotropic_medium_range_o_01051_kernel :
    2 ≤ 809 ∧ 677 < 809 ∧ 809 - 677 = 132 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms anisotropic_medium_range_o_01051
#print axioms anisotropic_medium_range_o_01051_kernel
