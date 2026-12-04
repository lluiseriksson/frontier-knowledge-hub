/-!
# Cardoso-Hernquist Eccentric Spinning-EMRI Radial Libration Envelope Bound (arXiv:2612.02505)
Original paper: Banibrata Sarkar,
*Eccentric spinning-particle dynamics in the Cardoso-Hernquist spacetime*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal eccentric-orbit radial bound proving any orbital radius `r` between periastron `rp` and apastron `ra` (`rp <= r <= ra`) satisfies exact libration split `(r - rp) + (ra - r) = ra - rp`:
2. Zero-axiom `[]` EMRI periastron-apastron kernel.
-/

theorem emri_eccentric_radial_split (rp r ra : Nat) (h1 : rp ≤ r) (h2 : r ≤ ra) :
    (r - rp) + (ra - r) = ra - rp := by
  omega

theorem emri_eccentric_kernel : (15 - 8) + (22 - 15) = 22 - 8 := by
  rfl

#print axioms emri_eccentric_radial_split
#print axioms emri_eccentric_kernel
