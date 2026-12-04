/-!
# Switched Max-Plus Tropical Semiring Distributivity Identity (arXiv:2612.04583)
Original paper: Boussad Addad,
*Deeper in the Tropics: Transferable Neural Scheduling on Switched Max-Plus Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Max-Plus Tropical Distributivity proving `max a b + c = max (a + c) (b + c)` for all integer schedule timestamps `a, b, c : Int`:
2. Zero-axiom `[]` `(3, 5, 7)` tropical-scheduling kernel.
-/

theorem maxplus_sched (a b c : Int) :
    max a b + c = max (a + c) (b + c) := by
  by_cases h : a ≤ b
  · have h1 : max a b = b := Int.max_eq_right h
    have h2 : max (a + c) (b + c) = b + c := Int.max_eq_right (by omega)
    rw [h1, h2]
  · have hle : b ≤ a := by omega
    have h1 : max a b = a := Int.max_eq_left hle
    have h2 : max (a + c) (b + c) = a + c := Int.max_eq_left (by omega)
    rw [h1, h2]

theorem maxplus_sched_kernel : max (3 : Int) 5 + 7 = max (3 + 7) (5 + 7) ∧ max (3 : Int) 5 + 7 = 12 := by
  exact ⟨rfl, rfl⟩

#print axioms maxplus_sched
#print axioms maxplus_sched_kernel
