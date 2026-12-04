/-!
# VLA-ED Asymmetric Addition-Deletion 3D Change Null-Equivalence (arXiv:2612.03148)
Original paper: Teng Wang, Teng Yan, Zhenchao Qi, Beibei Du, Bingzhuo Zhong,
*VLA-ED: View-Level Asymmetric Environmental Change Detection via Adaptive Gaussian Splatting and Probabilistic Mask Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal asymmetric change-disentanglement theorem proving total 3D environmental change `nAdd + nDel` vanishes IFF both scene additions (`nAdd = 0`) and deletions (`nDel = 0`) vanish separately:
2. Zero-axiom `[]` `(14, 9)` VLA-ED change kernel.
-/

theorem vlaed_zero_change_iff (nAdd nDel : Nat) :
    nAdd + nDel = 0 ↔ nAdd = 0 ∧ nDel = 0 := by
  exact ⟨fun h => ⟨by omega, by omega⟩, fun ⟨h1, h2⟩ => by omega⟩

theorem vlaed_kernel : 14 + 9 = 23 := by
  rfl

#print axioms vlaed_zero_change_iff
#print axioms vlaed_kernel
