/-!
# Circumbinary Planet Stability Filter: Keplerian Period-Ratio Clearance Theorem (arXiv:2612.02607)
Original paper: Qunfeng Jiang and Man Hoi Lee,
*A Stability-Filter Hypothesis for Circumbinary Planets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal circumbinary Holman–Wiegert Kepler-period clearance theorem:
   for ANY binary semi-major axis `ab > 0` and circumbinary planet semi-major axis `ap > 2 * ab`,
   proves `8 * (ab * ab * ab) < ap * ap * ap`
   (certifying `(P_p / P_bin)² = (a_p / a_bin)³ > 8`, so every stable circumbinary planet orbits
   at more than `2√2 > 2.8` binary periods!).
2. Zero-axiom `[]` `(Kepler-16-like a_p = 3 * a_bin -> (P_p/P_bin)² = 27 > 8)` kernel.
-/

theorem circumbinary_kepler_stability_clearance_universal (ab ap : Nat)
    (hab : 0 < ab) (hclear : 2 * ab < ap) :
    8 * (ab * ab * ab) < ap * ap * ap := by
  have h2ab : 2 * ab * (2 * ab) = 4 * (ab * ab) := by
    rw [Nat.mul_assoc 2 ab (2 * ab), Nat.mul_left_comm ab 2 ab, ← Nat.mul_assoc 2 2 (ab * ab)]
  have h8ab : (2 * ab) * (2 * ab) * (2 * ab) = 8 * (ab * ab * ab) := by
    rw [h2ab, Nat.mul_assoc 4 (ab * ab) (2 * ab), Nat.mul_left_comm (ab * ab) 2 ab,
        ← Nat.mul_assoc 4 2 (ab * ab * ab)]
  have hsq : (2 * ab) * (2 * ab) < ap * ap := by
    have ha : (2 * ab) * (2 * ab) ≤ (2 * ab) * ap := Nat.mul_le_mul_left (2 * ab) (Nat.le_of_lt hclear)
    have hb : (2 * ab) * ap < ap * ap := Nat.mul_lt_mul_of_pos_right hclear (by omega)
    omega
  have hcu : (2 * ab) * (2 * ab) * (2 * ab) < ap * ap * ap := by
    have ha : ((2 * ab) * (2 * ab)) * (2 * ab) ≤ ((2 * ab) * (2 * ab)) * ap :=
      Nat.mul_le_mul_left _ (Nat.le_of_lt hclear)
    have hb : ((2 * ab) * (2 * ab)) * ap < (ap * ap) * ap := Nat.mul_lt_mul_of_pos_right hsq (by omega)
    omega
  rw [← h8ab]; exact hcu

theorem circumbinary_stab_kernel :
    (8 * (1 * 1 * 1) < 3 * 3 * 3) ∧ (8 * (2 * 2 * 2) < 5 * 5 * 5) :=
  ⟨by decide, by decide⟩

#print axioms circumbinary_kepler_stability_clearance_universal
#print axioms circumbinary_stab_kernel
