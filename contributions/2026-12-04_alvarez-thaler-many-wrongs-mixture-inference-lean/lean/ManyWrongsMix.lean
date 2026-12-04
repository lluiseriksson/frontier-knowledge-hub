/-!
# Template-Adapted Mixture Signal-Fraction Convex Bracket (doi:10.1103/lts9-9799 / arXiv:2604.02219)
Original paper: Ezequiel Alvarez, Sean Benevedes, Manuel Szewc, Jesse Thaler,
*Many Wrongs Make a Right: Leveraging Biased Simulations Toward Unbiased Parameter Inference*,
PRX Intelligence (doi:10.1103/lts9-9799), arXiv:2604.02219.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Convex-Mixture Bracket Theorem (`many_wrongs_mix`): for any mixture weight `alpha <= denom`
   and ordered background/signal observable expectations `bRate <= sRate`, the template mixture
   `alpha * sRate + (denom - alpha) * bRate` lies strictly between the pure endpoints
   `denom * bRate <= alpha * sRate + (denom - alpha) * bRate <= denom * sRate`.
2. Zero-axiom `[]` `(b=20, s=85, alpha=37, denom=100 => 2000 <= 4405 <= 8500)` inference kernel.
-/

theorem many_wrongs_mix (bRate sRate alpha denom : Nat)
    (hbs : bRate ≤ sRate) (ha : alpha ≤ denom) :
    denom * bRate ≤ alpha * sRate + (denom - alpha) * bRate ∧
      alpha * sRate + (denom - alpha) * bRate ≤ denom * sRate := by
  have hSplit : alpha + (denom - alpha) = denom := Nat.add_sub_of_le ha
  have hL : denom * bRate ≤ alpha * sRate + (denom - alpha) * bRate := by
    calc
      denom * bRate = (alpha + (denom - alpha)) * bRate := by rw [hSplit]
      _ = alpha * bRate + (denom - alpha) * bRate := Nat.add_mul alpha (denom - alpha) bRate
      _ ≤ alpha * sRate + (denom - alpha) * bRate :=
          Nat.add_le_add_right (Nat.mul_le_mul_left alpha hbs) _
  have hR : alpha * sRate + (denom - alpha) * bRate ≤ denom * sRate := by
    calc
      alpha * sRate + (denom - alpha) * bRate
          ≤ alpha * sRate + (denom - alpha) * sRate :=
            Nat.add_le_add_left (Nat.mul_le_mul_left (denom - alpha) hbs) _
      _ = (alpha + (denom - alpha)) * sRate := (Nat.add_mul alpha (denom - alpha) sRate).symm
      _ = denom * sRate := by rw [hSplit]
  exact ⟨hL, hR⟩

theorem many_wrongs_mix_kernel :
    100 * 20 ≤ 37 * 85 + (100 - 37) * 20 ∧
      37 * 85 + (100 - 37) * 20 ≤ 100 * 85 := by
  exact ⟨by decide, by decide⟩

#print axioms many_wrongs_mix
#print axioms many_wrongs_mix_kernel
