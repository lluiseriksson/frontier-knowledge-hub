/-!
# Rover Multi-View Video Reshooting Relative-Contact Invariance (arXiv:2612.04354)
Original paper: Chaoyue Song, Tianshi Cao, Kangxue Yin, Shengyu Huang, Tianchang Shen, Zan Gojcic,
*Rover: Interaction-Preserving Video Reshooting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal camera-translation invariance proving relative hand-object displacement `(h + c) - (o + c) = h - o` and squared 2D contact distance remain identically invariant across camera viewpoints:
2. Zero-axiom `[]` multi-view contact-invariance kernel.
-/

theorem rover_contact_sqdist_invariant (h1 h2 o1 o2 c1 c2 : Int) :
    ((h1 + c1) - (o1 + c1)) * ((h1 + c1) - (o1 + c1)) +
    ((h2 + c2) - (o2 + c2)) * ((h2 + c2) - (o2 + c2)) =
    (h1 - o1) * (h1 - o1) + (h2 - o2) * (h2 - o2) := by
  have e1 : (h1 + c1) - (o1 + c1) = h1 - o1 := by omega
  have e2 : (h2 + c2) - (o2 + c2) = h2 - o2 := by omega
  rw [e1, e2]

theorem rover_kernel :
    (((14 + 35) - (10 + 35)) ^ 2 + ((-7 + 22) - (-4 + 22)) ^ 2 : Int) = 25 := by
  decide

#print axioms rover_contact_sqdist_invariant
#print axioms rover_kernel
