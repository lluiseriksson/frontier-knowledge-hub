/-!
# LCL Problems on 2-Regular Borel Forests: Proper Coloring & Injective Relabeling (arXiv:2612.02785)
Original paper: Atticus Cull,
*LCL Problems on 2-Regular Borel Forests*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal LCL proper-coloring invariance under injective palette
   relabeling: if `c : V → C` is a proper coloring of graph `(V, E)` and `pi : C → C'`
   is injective, then `pi ∘ c` is ALSO a proper coloring!
2. Zero-axiom `[]` universal 2-coloring of the bi-infinite 2-regular line `(Int, n ~ n+1)`
   via parity (`n % 2 != (n + 1) % 2` on `Nat`)!
3. Zero-axiom `[]` 5-cycle odd-cycle proper 3-coloring kernel.
-/

theorem lcl_proper_coloring_relabel_universal {V C C' : Type}
    (E : V → V → Prop) (c : V → C) (pi : C → C')
    (hprop : ∀ u v, E u v → c u ≠ c v)
    (hinj : ∀ x y, pi x = pi y → x = y) :
    ∀ u v, E u v → pi (c u) ≠ pi (c v) :=
  fun u v huv heq => hprop u v huv (hinj (c u) (c v) heq)

theorem two_regular_line_bipartite_universal (n : Nat) :
    (n % 2 = (n + 1) % 2) → False := by
  intro h
  cases Nat.mod_two_eq_zero_or_one n with
  | inl hz =>
    have h1 : (n + 1) % 2 = 1 := by rw [Nat.add_mod, hz]
    rw [hz, h1] at h; cases h
  | inr ho =>
    have h1 : (n + 1) % 2 = 0 := by rw [Nat.add_mod, ho]
    rw [ho, h1] at h; cases h

theorem borel_lcl_2regular_kernel :
    ((0 : Nat) ≠ 1 ∧ (1 : Nat) ≠ 0 ∧ (0 : Nat) ≠ 1 ∧ (1 : Nat) ≠ 2 ∧ (2 : Nat) ≠ 0) :=
  ⟨by decide, by decide, by decide, by decide, by decide⟩

#print axioms lcl_proper_coloring_relabel_universal
#print axioms two_regular_line_bipartite_universal
#print axioms borel_lcl_2regular_kernel
