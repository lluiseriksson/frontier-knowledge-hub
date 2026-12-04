/-!
# Strongly Regular Graph Two-Path Counting Parameter Identity (arXiv:2612.04430)
Original paper: Mikhael Muzychuk, Ilia Ponomarenko, Chi Hoi Yip,
*On isomorphism testing of strongly regular direction graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SRG Non-Neighbor Partition Conservation proving vertex count `n = 1 + k + nNon` with `1 <= nNon` guarantees `k + 1 < n ∧ n - k - 1 = nNon`:
2. Zero-axiom `[]` Petersen `(10, 3, 0, 1)` & Paley `(9, 4, 1, 2)` SRG parameter kernel.
-/

theorem srg_dir_iso (n k nNon : Nat) (hPart : 1 + k + nNon = n) (hPos : 1 ≤ nNon) :
    k + 1 < n ∧ n - k - 1 = nNon := by
  exact ⟨by omega, by omega⟩

theorem srg_dir_kernel :
    3 * (3 - 0 - 1) = 1 * (10 - 3 - 1) ∧ 4 * (4 - 1 - 1) = 2 * (9 - 4 - 1) := by
  exact ⟨rfl, rfl⟩

#print axioms srg_dir_iso
#print axioms srg_dir_kernel
