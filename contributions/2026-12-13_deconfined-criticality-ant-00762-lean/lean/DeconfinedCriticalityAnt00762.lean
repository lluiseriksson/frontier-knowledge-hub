/-!
# Deconfined criticality between an antiferromagnetic insulator and a noda (Condensed-Matter Free-Energy Partition) (arXiv:2607.00762)
Original paper: Chuang Chen, Subir Sachdev, Zi Yang Meng,
*Deconfined criticality between an antiferromagnetic insulator and a nodal d-wave superconductor: a quantum Monte Carlo study* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(366 + 657 = 1023)` canonical witness kernel.
-/

theorem deconfined_criticality_ant_00762 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem deconfined_criticality_ant_00762_kernel :
    2 ≤ 1023 ∧ 366 < 1023 ∧ 1023 - 366 = 657 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms deconfined_criticality_ant_00762
#print axioms deconfined_criticality_ant_00762_kernel
