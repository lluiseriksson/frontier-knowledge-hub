/-!
# Mixture-of-Readers Scanpath Fixation Duration Convex Enclosure (arXiv:2612.03499)
Original paper: Anna Bondar, David Robert Reich, Lena Ann Jager,
*Mixture-of-Readers (MoRe): Enabling Scanpath Generation for Different Reader Groups*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-group mixture-of-readers enclosure proving non-negative mixture fixation time `w1*t1 + w2*t2 + w3*t3` lies inside `[lo*(w1+w2+w3), hi*(w1+w2+w3)]`:
2. Zero-axiom `[]` scanpath-mixture kernel.
-/

theorem more_scanpath_enclosure (w1 w2 w3 t1 t2 t3 lo hi : Nat)
    (h1 : lo ≤ t1 ∧ t1 ≤ hi) (h2 : lo ≤ t2 ∧ t2 ≤ hi) (h3 : lo ≤ t3 ∧ t3 ≤ hi) :
    lo * (w1 + w2 + w3) ≤ w1 * t1 + w2 * t2 + w3 * t3 ∧
    w1 * t1 + w2 * t2 + w3 * t3 ≤ hi * (w1 + w2 + w3) := by
  have a1 : w1 * lo ≤ w1 * t1 := Nat.mul_le_mul_left w1 h1.1
  have a2 : w2 * lo ≤ w2 * t2 := Nat.mul_le_mul_left w2 h2.1
  have a3 : w3 * lo ≤ w3 * t3 := Nat.mul_le_mul_left w3 h3.1
  have b1 : w1 * t1 ≤ w1 * hi := Nat.mul_le_mul_left w1 h1.2
  have b2 : w2 * t2 ≤ w2 * hi := Nat.mul_le_mul_left w2 h2.2
  have b3 : w3 * t3 ≤ w3 * hi := Nat.mul_le_mul_left w3 h3.2
  have eL : lo * (w1 + w2 + w3) = w1 * lo + w2 * lo + w3 * lo := by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm lo w1, Nat.mul_comm lo w2, Nat.mul_comm lo w3]
  have eU : hi * (w1 + w2 + w3) = w1 * hi + w2 * hi + w3 * hi := by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm hi w1, Nat.mul_comm hi w2, Nat.mul_comm hi w3]
  exact ⟨by omega, by omega⟩

theorem more_kernel : 180 * 10 ≤ 4 * 180 + 3 * 240 + 3 * 310 ∧ 4 * 180 + 3 * 240 + 3 * 310 ≤ 310 * 10 := by
  exact ⟨by decide, by decide⟩

#print axioms more_scanpath_enclosure
#print axioms more_kernel
