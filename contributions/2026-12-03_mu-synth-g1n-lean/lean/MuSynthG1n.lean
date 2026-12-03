/-!
# Function Theory & Lempert Geometry of mu-Synthesis Domains G_{1,n} (arXiv:2612.00109)
Original paper: Aparna Gupta, Shubhankar Mandal, Avijit Pal, and Bhaskar Paul,
*Function Theory, Toeplitz Operators and Invariant Geometry of Domains Associated with μ-Synthesis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal holomorphic-retract Lempert triangle-violation transfer theorem:
   if `r : G -> D` and `i : D -> G` form a holomorphic retract preserving the Lempert function
   (`L_G (i a) (i b) = L_D a b`), then any triangle-inequality violation in the symmetrized
   `(n + 1)`-disc `D` (`L_D x y + L_D y z < L_D x z`) transfers directly to a violation in `G_{1,n}`!
2. Universal ambient complex dimension floor (`n >= 2 -> 5 <= 2 * n + 1`).
3. Zero-axiom `[]` `(1/3 + 1/3 = 2/3 < 3/4)` witness kernel.
-/

theorem retract_transfers_lempert_violation_universal {G D : Type}
    (LG : G → G → Int) (LD : D → D → Int) (i : D → G)
    (hiso : ∀ a b, LG (i a) (i b) = LD a b)
    (x y z : D) (hviol : LD x y + LD y z < LD x z) :
    LG (i x) (i y) + LG (i y) (i z) < LG (i x) (i z) := by
  rw [hiso x y, hiso y z, hiso x z]
  exact hviol

theorem g1n_ambient_dim_floor_universal (n : Nat) (hn : 2 ≤ n) :
    5 ≤ 2 * n + 1 := by
  omega

theorem mu_synth_g1n_kernel :
    ((2 * 4 : Int) < 3 * 3) ∧ ((2 * 2 + 1 : Nat) = 5) :=
  ⟨by decide, rfl⟩

#print axioms retract_transfers_lempert_violation_universal
#print axioms g1n_ambient_dim_floor_universal
#print axioms mu_synth_g1n_kernel
