/-!
# Achiral (2m,m) Graphene Nanoribbon Chiral-Vector Norm Identity (arXiv:2612.04606)
Original paper: Lyuba Malysheva,
*Green's functions for semi-infinite narrow achiral (2m,m) nanoribbons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hexagonal Chiral-Vector Norm proving for chiral indices `(2 * m, m)` with `1 <= m`, the hexagonal metric norm `(2 * m)^2 + (2 * m) * m + m^2` equals exact `7 * (m * m)` and strictly exceeds `m * m`.
2. Zero-axiom `[]` `(m = 3 -> 36 + 18 + 9 = 63 = 7 * 9)` (2m,m) nanoribbon kernel.
-/

theorem achiral_2mm_nr (m : Nat) (h : 1 ≤ m) :
    (2 * m) * (2 * m) + (2 * m) * m + m * m = 7 * (m * m) ∧ m * m < 7 * (m * m) := by
  have hEq : (2 * m) * (2 * m) + (2 * m) * m + m * m = 7 * (m * m) := by
    have hA : (2 * m) * (2 * m) = 4 * (m * m) := by
      calc (2 * m) * (2 * m) = 2 * (m * (2 * m)) := Nat.mul_assoc 2 m (2 * m)
        _ = 2 * ((2 * m) * m) := by rw [Nat.mul_comm m (2 * m)]
        _ = 2 * (2 * (m * m)) := by rw [Nat.mul_assoc 2 m m]
        _ = 4 * (m * m) := (Nat.mul_assoc 2 2 (m * m)).symm
    have hB : (2 * m) * m = 2 * (m * m) := Nat.mul_assoc 2 m m
    rw [hA, hB]
    omega
  have hPos : 1 ≤ m * m := Nat.mul_pos (by omega) (by omega)
  exact ⟨hEq, by omega⟩

theorem achiral_2mm_nr_kernel :
    (2 * 3) * (2 * 3) + (2 * 3) * 3 + 3 * 3 = 7 * (3 * 3) ∧ 3 * 3 < 7 * (3 * 3) := by
  exact ⟨rfl, by decide⟩

#print axioms achiral_2mm_nr
#print axioms achiral_2mm_nr_kernel
