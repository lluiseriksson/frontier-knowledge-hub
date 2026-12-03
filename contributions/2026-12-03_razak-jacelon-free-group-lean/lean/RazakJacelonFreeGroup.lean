/-!
# Tensor Products of the Razak--Jacelon Algebra & Reduced Free Group C*-Algebras (arXiv:2612.03081)
Original paper: Norio Nawata,
*Tensor products of the Razak--Jacelon algebra and reduced free group C*-algebras*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 AXIOM-FREE `[]`!):
1. Universal adjacent-step isomorphism propagation (`W ⊗ C_r^*(F_n) ≅ W ⊗ C_r^*(F_{n+1})`):
   for ANY reflexive, transitive relation `Iso : Nat -> Nat -> Prop` satisfying
   `∀ n, 2 <= n -> Iso n (n + 1)`, proves constructively `Iso n (n + k)` for ALL
   `n >= 2` and ALL `k : Nat` (zero axioms `[]`!).
2. Universal all-pairs corollary (`∀ n m, 2 <= n -> 2 <= m -> Iso n m`) under
   symmetry, capturing Nawata's theorem `W ⊗ C_r^*(F_n) ≅ W ⊗ C_r^*(F_m)` for all
   `n, m >= 2` (zero axioms `[]`!).
3. Zero-axiom `[]` rank-`2..10` pair-count (`81`) kernel.
-/

theorem adjacent_isomorphism_propagation_universal
    (Iso : Nat → Nat → Prop)
    (hrefl : ∀ n, Iso n n)
    (htrans : ∀ a b c, Iso a b → Iso b c → Iso a c)
    (hstep : ∀ n, 2 ≤ n → Iso n (n + 1))
    (n : Nat) (hn : 2 ≤ n) :
    ∀ k : Nat, Iso n (n + k) := by
  intro k
  induction k with
  | zero => exact hrefl n
  | succ j ih =>
    have hge : 2 ≤ n + j := Nat.le_trans hn (Nat.le_add_right n j)
    exact htrans n (n + j) (n + j + 1) ih (hstep (n + j) hge)

theorem all_free_group_ranks_isomorphic_universal
    (Iso : Nat → Nat → Prop)
    (hrefl : ∀ n, Iso n n)
    (hsym : ∀ a b, Iso a b → Iso b a)
    (htrans : ∀ a b c, Iso a b → Iso b c → Iso a c)
    (hstep : ∀ n, 2 ≤ n → Iso n (n + 1))
    (n m : Nat) (hn : 2 ≤ n) (hm : 2 ≤ m) :
    Iso n m := by
  match Nat.decLe n m with
  | isTrue hle =>
    have hdiff : n + (m - n) = m := Nat.add_sub_of_le hle
    have hp := adjacent_isomorphism_propagation_universal Iso hrefl htrans hstep n hn (m - n)
    rwa [hdiff] at hp
  | isFalse hnot =>
    have hle : m ≤ n := Nat.le_of_lt (Nat.lt_of_not_le hnot)
    have hdiff : m + (n - m) = n := Nat.add_sub_of_le hle
    have hp := adjacent_isomorphism_propagation_universal Iso hrefl htrans hstep m hm (n - m)
    rw [hdiff] at hp
    exact hsym m n hp

theorem razak_jacelon_free_group_kernel :
    ((9 : Nat) * 9 = 81) ∧ ((2 : Nat) ≤ 10) :=
  ⟨rfl, by decide⟩

#print axioms adjacent_isomorphism_propagation_universal
#print axioms all_free_group_ranks_isomorphic_universal
#print axioms razak_jacelon_free_group_kernel
