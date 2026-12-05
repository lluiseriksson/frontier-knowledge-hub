/-!
# FAST 19-Beam RFI Spatial-Veto On-Target vs Off-Target Beam Partition (arXiv:2612.05154)
Original paper: Zhen-Zhao Tao, Yong-Zheng Li, Jian-Kang Li, Bo-Lun Huang, Hong-Feng Wang, Kai Hu, Dan-Dan Zhang, Tong-Jie Zhang,
*A Multibeam Track-Score Filtering Framework for FAST Narrowband Technosignature Searches toward K2-18*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multibeam Spatial-Veto Conservation proving `1 <= nOn < nBeams` on-target beams leave strictly positive off-target RFI-veto beams `1 <= nBeams - nOn ∧ nBeams - nOn < nBeams` obeying `nOn + (nBeams - nOn) = nBeams` (`1 + 18 = 19` for FAST).
2. Zero-axiom `[]` `(1 central + 18 veto beams = 19)` FAST K2-18 SETI kernel.
-/

theorem fast_k218_seti (nOn nBeams : Nat) (h1 : 1 ≤ nOn) (h2 : nOn < nBeams) :
    1 ≤ nBeams - nOn ∧ nBeams - nOn < nBeams ∧ nOn + (nBeams - nOn) = nBeams := by
  exact ⟨by omega, by omega, by omega⟩

theorem fast_k218_seti_kernel :
    1 ≤ 19 - 1 ∧ 19 - 1 < 19 ∧ 1 + (19 - 1) = 19 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fast_k218_seti
#print axioms fast_k218_seti_kernel
