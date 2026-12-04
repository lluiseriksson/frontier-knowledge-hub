/-!
# Tidal-Disruption-Event 2025aarm Rise-and-Decline Lightcurve Baseline Conservation (arXiv:2612.02412)
Original paper: Joshua Candanoza, Kishore C. Patra, Ryan J. Foley, Vivienne F. Baldassare, C. Tanner Murphey, Allison E. Acosta,
*A Comprehensive Early-Time Study of the Nearby Tidal Disruption Event 2025aarm*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal lightcurve-epoch conservation proving ordered TDE discovery, peak, and late-time epochs `t0 <= tPeak <= tLate` satisfy exact additive duration `(tPeak - t0) + (tLate - tPeak) = tLate - t0`:
2. Zero-axiom `[]` `(10, 38, 125)`-day TDE 2025aarm kernel.
-/

theorem tde_2025aarm_epoch_telescope (t0 tPeak tLate : Nat) (h1 : t0 ≤ tPeak) (h2 : tPeak ≤ tLate) :
    (tPeak - t0) + (tLate - tPeak) = tLate - t0 := by
  omega

theorem tde_2025aarm_kernel : (38 - 10) + (125 - 38) = 125 - 10 := by
  rfl

#print axioms tde_2025aarm_epoch_telescope
#print axioms tde_2025aarm_kernel
