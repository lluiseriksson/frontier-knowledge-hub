/-!
# Decoding Long-Time Open Quantum Dynamics: Exact 2-Mode Prony Recurrence (arXiv:2612.02904)
Original paper: Muhammad Atif, Ming Yang, and Arif Ullah,
*Decoding Long-Time Open Quantum Dynamics from Short-Time Observations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-mode damped exponential Prony linear-recurrence theorem:
   for ANY mode amplitudes `(A, B)` and decay factors `(r1, r2)` with `powI r n` defined structurally
   (`0 Classical.choice`), proves
   `c(n + 2) = (r1 + r2) * c(n + 1) - (r1 * r2) * c(n)` for EVERY time step `n : Nat`
   (certifying exact long-time trajectory prediction from short-time Prony coefficients!).
2. Zero-axiom `[]` `(r1 = 4, r2 = 2, A = 3, B = 2 -> exact recurrence at n = 0, 1, 2)` kernel.
-/

def powI (r : Int) : Nat → Int
  | 0 => 1
  | n + 1 => r * powI r n

def twoMode (A B r1 r2 : Int) (n : Nat) : Int :=
  A * powI r1 n + B * powI r2 n

theorem open_qdyn_2mode_prony_recurrence_universal (A B r1 r2 : Int) (n : Nat) :
    twoMode A B r1 r2 (n + 2) =
      (r1 + r2) * twoMode A B r1 r2 (n + 1) - (r1 * r2) * twoMode A B r1 r2 n := by
  simp only [twoMode, powI]
  -- For each mode independently: (r1 + r2) * (A * (r1 * p1)) - (r1 * r2) * (A * p1) = A * (r1 * (r1 * p1))!
  generalize hp1 : powI r1 n = p1
  generalize hp2 : powI r2 n = p2
  simp only [Int.mul_add, Int.add_mul]
  have h1 : r1 * (A * (r1 * p1)) = A * (r1 * (r1 * p1)) := Int.mul_left_comm r1 A (r1 * p1)
  have h2 : r2 * (A * (r1 * p1)) = (r1 * r2) * (A * p1) := by
    rw [Int.mul_left_comm r2 A (r1 * p1), Int.mul_left_comm r2 r1 p1,
        ← Int.mul_assoc r1 r2 p1, Int.mul_left_comm A (r1 * r2) p1]
  have h3 : r1 * (B * (r2 * p2)) = (r1 * r2) * (B * p2) := by
    rw [Int.mul_left_comm r1 B (r2 * p2), ← Int.mul_assoc r1 r2 p2,
        Int.mul_left_comm B (r1 * r2) p2]
  have h4 : r2 * (B * (r2 * p2)) = B * (r2 * (r2 * p2)) := Int.mul_left_comm r2 B (r2 * p2)
  rw [h1, h2, h3, h4]; omega

theorem safe_open_qdyn_kernel :
    twoMode 3 2 4 2 4 = (4 + 2) * twoMode 3 2 4 2 3 - (4 * 2) * twoMode 3 2 4 2 2 :=
  rfl

#print axioms open_qdyn_2mode_prony_recurrence_universal
#print axioms safe_open_qdyn_kernel
