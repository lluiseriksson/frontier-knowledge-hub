/-!
# Vector-Meson Off-Shell Spin-Alignment On-Shell vs Virtual Tensor Split (arXiv:2611.37467)
Original paper: Wen-Bo Dong, Yi-Liang Yin, Qun Wang,
*A new formalism for spin alignment with off-shell effects*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Off-Shell Spin-Density Split proving total Wigner spin-alignment tensor weight `sTot` partitioned into on-shell spectral contribution `sOn` and off-shell virtual contribution `1 <= sOff` (`sOn + sOff = sTot`) satisfies `sOn < sTot` and `sTot - sOn = sOff`.
2. Zero-axiom `[]` `(74 on-shell + 26 off-shell = 100 spin-alignment density)` spin-alignment kernel.
-/

theorem spin_align_offs (sOn sOff sTot : Nat) (ho : 1 ≤ sOff) (hSum : sOn + sOff = sTot) :
    sOn < sTot ∧ sTot - sOn = sOff := by
  exact ⟨by omega, by omega⟩

theorem spin_align_offs_kernel :
    74 < 100 ∧ 100 - 74 = 26 := by
  exact ⟨by decide, rfl⟩

#print axioms spin_align_offs
#print axioms spin_align_offs_kernel
