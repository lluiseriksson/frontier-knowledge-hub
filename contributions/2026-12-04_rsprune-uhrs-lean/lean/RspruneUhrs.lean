/-!
# RSPrune Ultra-High-Resolution Remote-Sensing Visual-Token Pruning Savings (arXiv:2612.06109)
Original paper: Sihang Zhao, Chengjie Jiang, Jing Li, Yunqi Zhou, Jiafeng Yan, Jonathan Li,
*RSPrune: Removal-Sensitivity-Guided Visual Token Pruning for Ultra-High-Resolution Remote Sensing MLLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal UHRS Multi-Tile Token Savings proving retaining `kKeep < nUhrs` sensitivity-selected tokens per tile across `tiles >= 1` satellite tiles strictly slashes MLLM token budget `tiles * kKeep < tiles * nUhrs` by exact `tiles * (nUhrs - kKeep)`:
2. Zero-axiom `[]` `(16 * 128 + 16 * 896 = 16 * 1024)` RSPrune kernel.
-/

theorem rsprune_uhrs (tiles kKeep nUhrs : Nat) (hT : 1 ≤ tiles) (hK : kKeep < nUhrs) :
    tiles * kKeep < tiles * nUhrs ∧
    tiles * kKeep + tiles * (nUhrs - kKeep) = tiles * nUhrs := by
  have h1 : tiles * kKeep < tiles * nUhrs := Nat.mul_lt_mul_of_pos_left hK (by omega)
  have h2 : tiles * kKeep + tiles * (nUhrs - kKeep) = tiles * nUhrs := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  exact ⟨h1, h2⟩

theorem rsprune_uhrs_kernel :
    16 * 128 < 16 * 1024 ∧ 16 * 128 + 16 * (1024 - 128) = 16 * 1024 := by
  exact ⟨by decide, rfl⟩

#print axioms rsprune_uhrs
#print axioms rsprune_uhrs_kernel
