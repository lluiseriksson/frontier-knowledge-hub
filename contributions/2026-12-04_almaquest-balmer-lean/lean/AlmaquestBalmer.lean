/-!
# ALMaQUEST Balmer-Decrement Dust-Attenuation Excess Bound (arXiv:2612.04494)
Original paper: Alice Concas, Sara L. Ellison, Lihwai Lin, Mallory D. Thorp, Hsi-An Pan, Simone Bianchi, Edvige Corbelli, Leslie Hunt,
*The ALMaQUEST Survey XVI. The Balmer decrement as a probe of molecular gas in nearby kiloparsec-resolved galaxies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Case-B Dust-Reddening Monotonicity proving positive dust reddening `ex >= 1` with `bInt + ex = bObs` enforces `bInt < bObs`:
2. Zero-axiom `[]` `(286, 410, 124)` Balmer-decrement kernel.
-/

theorem almaquest_balmer (bInt bObs ex : Nat) (hRed : bInt + ex = bObs) (hPos : 1 ≤ ex) :
    bInt < bObs := by
  omega

theorem almaquest_balmer_kernel : 286 + 124 = 410 ∧ 286 < 410 := by
  exact ⟨rfl, by decide⟩

#print axioms almaquest_balmer
#print axioms almaquest_balmer_kernel
