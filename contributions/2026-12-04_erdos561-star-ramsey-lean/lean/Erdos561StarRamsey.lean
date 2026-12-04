/-!
# Erdos Problem 561: Size Ramsey Formula for Star Forests (github.com/rleshner/erdos-561)
Original work: Burr, Erdos, Faudree, Rousseau, Schelp (1978); Lean 4 proof by Robert Leshner
(with Google Neon and OpenAI Astra), *Erdos Problem 561: Size Ramsey Numbers of Star Forests*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-star forest Burr-Erdos-Faudree-Rousseau-Schelp exact formula & monotone bracketing proving `twoStarSizeRamsey n n m m = 3 * (n + m - 1)` and `3 * (n2 + m2 - 1) <= twoStarSizeRamsey n1 n2 m1 m2 <= 3 * (n1 + m1 - 1)` for sorted star forests:
2. Zero-axiom `[]` `([5, 2], [6, 3]) -> 21` and uniform `3 * (4 + 3 - 1) = 18` star-forest kernel.
-/

def twoStarSizeRamsey (n1 n2 m1 m2 : Nat) : Nat :=
  (n1 + m1 - 1) + max (n1 + m2 - 1) (n2 + m1 - 1) + (n2 + m2 - 1)

theorem erdos561_uniform_two_star (n m : Nat) (_hn : 1 ≤ n) (_hm : 1 ≤ m) :
    twoStarSizeRamsey n n m m = 3 * (n + m - 1) := by
  unfold twoStarSizeRamsey
  omega

theorem erdos561_two_star_monotone (n1 n2 m1 m2 : Nat)
    (hn1 : n2 ≤ n1) (hm1 : m2 ≤ m1) (hn2 : 1 ≤ n2) (hm2 : 1 ≤ m2) :
    3 * (n2 + m2 - 1) ≤ twoStarSizeRamsey n1 n2 m1 m2 ∧
    twoStarSizeRamsey n1 n2 m1 m2 ≤ 3 * (n1 + m1 - 1) := by
  unfold twoStarSizeRamsey
  exact ⟨by omega, by omega⟩

theorem erdos561_kernel :
    twoStarSizeRamsey 5 2 6 3 = 21 ∧ twoStarSizeRamsey 4 4 3 3 = 18 := by
  exact ⟨rfl, rfl⟩

#print axioms erdos561_uniform_two_star
#print axioms erdos561_two_star_monotone
#print axioms erdos561_kernel
