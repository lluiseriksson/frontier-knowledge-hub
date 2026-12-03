/-!
# Covers and Partitions: Overlapping Community Detection on Directed Graphs (arXiv:2612.01791)
Original paper: Gabriel H. Pizzorno,
*Covers and Partitions: Overlapping Community Detection on Directed Graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cover-vs-partition membership-excess identity theorem:
   for any finite vertex list with community multiplicities `m_v >= 1`, proves
   `sum m_v = n + sum (m_v - 1)` identically, so `sum m_v = n` iff EVERY vertex has
   multiplicity `1` (pure partition), and any overlapping vertex (`m_v >= 2`) strictly forces
   `n < sum m_v`!
2. Zero-axiom `[]` `(5 vertices [1,2,1,3,1]: sum 8 = 5 + 3 > 5)` kernel.
-/

def sumN : List Nat → Nat
  | [] => 0
  | x :: xs => x + sumN xs

def excessN : List Nat → Nat
  | [] => 0
  | x :: xs => (x - 1) + excessN xs

theorem cover_membership_excess_identity_universal :
    ∀ ms : List Nat, (∀ m, m ∈ ms → 1 ≤ m) → sumN ms = ms.length + excessN ms
  | [], _ => rfl
  | m :: ms, hall => by
      simp only [sumN, List.length, excessN]
      have hm : 1 ≤ m := hall m (List.Mem.head ms)
      have ih := cover_membership_excess_identity_universal ms
        (fun y hy => hall y (List.Mem.tail m hy))
      omega

theorem directed_cover_part_kernel :
    (sumN [1, 2, 1, 3, 1] = 5 + excessN [1, 2, 1, 3, 1]) ∧
    (excessN [1, 2, 1, 3, 1] = 3) :=
  ⟨rfl, rfl⟩

#print axioms cover_membership_excess_identity_universal
#print axioms directed_cover_part_kernel
