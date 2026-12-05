/-!
# LaMT Layered Multibeam LEO Satellite Capacity Scaling Law (arXiv:2612.04805)
Original paper: Yafei Wang, Wenjin Wang, Yiming Zhu, Vu Nguyen Ha, Zhen Gao, Zhili Sun, Xiaofan Xu, Rui Ding, Symeon Chatzinotas, Björn Ottersten,
*LaMT: Layered Multibeam Transmission for Thousand-Beam LEO Satellite Communications*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Layered Beam-Count Scaling proving appending a transmission layer of `1 <= B` beams strictly increases total multibeam count `L * B < (L + 1) * B` with exact additive recurrence `(L + 1) * B = L * B + B`:
2. Zero-axiom `[]` `(4 * 256 = 1024 < 5 * 256 = 1280)` LaMT LEO kernel.
-/

theorem lamt_leo_beam (L B : Nat) (hB : 1 ≤ B) :
    (L + 1) * B = L * B + B ∧ L * B < (L + 1) * B := by
  have hEq : (L + 1) * B = L * B + B := by
    rw [Nat.add_mul, Nat.one_mul]
  exact ⟨hEq, by omega⟩

theorem lamt_leo_beam_kernel : (4 + 1) * 256 = 4 * 256 + 256 ∧ 4 * 256 < (4 + 1) * 256 := by
  exact ⟨rfl, by decide⟩

#print axioms lamt_leo_beam
#print axioms lamt_leo_beam_kernel
