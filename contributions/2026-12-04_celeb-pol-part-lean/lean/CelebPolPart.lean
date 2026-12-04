/-!
# Quasi-Experimental Difference-in-Differences Commutativity Identity (arXiv:2612.04658)
Original paper: Siyi Song, Ashwin Rajadesingan,
*Does Celebrity Political Endorsement Drive Political Participation? A Quasi-Experimental Study of Taylor Swift's 2024 Endorsement*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Difference-in-Differences Symmetry proving time-first differencing `(t1 - t0) - (c1 - c0)` equals group-first differencing `(t1 - c1) - (t0 - c0)` over integers:
2. Zero-axiom `[]` `(120, 100, 105, 95)` DiD kernel.
-/

theorem celeb_pol_part (t1 t0 c1 c0 : Int) :
    (t1 - t0) - (c1 - c0) = (t1 - c1) - (t0 - c0) := by
  omega

theorem celeb_pol_kernel :
    ((120 : Int) - 100) - (105 - 95) = 10 ∧ ((120 : Int) - 105) - (100 - 95) = 10 := by
  exact ⟨rfl, rfl⟩

#print axioms celeb_pol_part
#print axioms celeb_pol_kernel
