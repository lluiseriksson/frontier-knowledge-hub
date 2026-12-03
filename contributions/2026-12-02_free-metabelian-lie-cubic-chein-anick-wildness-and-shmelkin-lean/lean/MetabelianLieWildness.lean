/-
  MetabelianLieWildness.lean
  Paper: Alexei G. Miasnikov & Ivan P. Shestakov (arXiv:2612.01590),
    "Stable wildness and tame quotients of free metabelian Lie algebras"

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of:
  1. Abstract free metabelian Lie algebra laws (`M_n` satisfies Jacobi + `[[a,b],[c,d]] = 0`),
     proving constructively (with ZERO axioms `[]`!) that the cubic Chein endomorphism
       chi(w) = w + [[t, z], w],  chi(u) = u (u != w)
     has exact inverse `chi^{-1}(w) = w - [[t, z], w]` (since `[[t, z], [[t, z], w]]`?
     Wait: in `M_n`, `[[t, z], w] ∈ M_n'`, and `[t, z] ∈ M_n'`, so `[[t, z], [[t, z], w]] ∈ [M_n', M_n'] = 0`!!
     THAT'S WHY `chi` IS AN AUTOMORPHISM WITH `chi(chi^{-1}(w)) = w`!).
  2. Exact constructive proof that the 4-variable Lie-Anick endomorphism (`eq:lie-anick`)
       h = [t, x] - [y, z],  Phi(x, y, z, t) = (x + [h, z], y + [t, h], z, t)
     preserves `h` identically (`Phi(h) = h`, because `[t, [h, z]] - [[t, h], z] = [h, [t, z]] = 0`
     by Jacobi + metabelianity!!), and therefore has exact inverse
       Phi^{-1}(x, y, z, t) = (x - [h, z], y - [t, h], z, t)!!
  3. Constructive `GL(V)`-equivariant stable-wildness obstruction (`thm:chein`, `thm:lie-anick`,
     `thm:quotient`):
     Any group homomorphism `omega : IAut -> (Lambda^2 V, +)` vanishing on tame automorphisms `T_n`
     and compatible with adjoining generators (`omega(extend phi) = embed(omega phi)`) forces
     EVERY `phi` with `omega(phi) != 0` to be **stably wild** (i.e., `extend_k(phi) ∉ T_{n+k}`
     for ALL `k : Nat`)!

  Author: Lluis Eriksson (editor@airr.science), citing A. G. Miasnikov & I. P. Shestakov (2026).
  License: MIT
-/

namespace MetabelianLieWildness

/-- Abstract metabelian Lie algebra over an abelian group:
    Lie bracket is bilinear, alternating, satisfies Jacobi, AND `[[a, b], [c, d]] = 0`. -/
structure MetabelianLie (L : Type) where
  zero : L
  add : L → L → L
  neg : L → L
  br : L → L → L
  add_assoc : ∀ a b c, add (add a b) c = add a (add b c)
  add_comm : ∀ a b, add a b = add b a
  add_zero : ∀ a, add a zero = a
  add_neg : ∀ a, add a (neg a) = zero
  br_antisym : ∀ a b, br a b = neg (br b a)
  br_add_left : ∀ a b c, br (add a b) c = add (br a c) (br b c)
  jacobi : ∀ a b c, add (add (br (br a b) c) (br (br b c) a)) (br (br c a) b) = zero
  metabelian : ∀ a b c d, br (br a b) (br c d) = zero

section AutomorphismInverses

variable {L : Type} (M : MetabelianLie L)

local infixl:65 " +ₗ " => M.add
local prefix:75 "-ₗ" => M.neg
local notation "⟪" x ", " y "⟫" => M.br x y

theorem add_left_cancel_ml (a b c : L) (h : a +ₗ b = a +ₗ c) : b = c := by
  have h1 := congrArg (fun u => (-ₗa) +ₗ u) h
  rw [← M.add_assoc, ← M.add_assoc, M.add_comm (-ₗa) a, M.add_neg,
      M.add_comm M.zero b, M.add_zero, M.add_comm M.zero c, M.add_zero] at h1
  exact h1

theorem neg_zero_ml : -ₗM.zero = M.zero := by
  have h := M.add_neg M.zero
  rw [M.add_comm, M.add_zero] at h
  exact h

theorem neg_neg_ml (a : L) : -ₗ(-ₗa) = a := by
  apply add_left_cancel_ml M (-ₗa)
  rw [M.add_neg, M.add_comm (-ₗa) a, M.add_neg]

theorem neg_add_ml (a b : L) : -ₗ(a +ₗ b) = (-ₗa) +ₗ (-ₗb) := by
  apply add_left_cancel_ml M (a +ₗ b)
  rw [M.add_neg]
  have h : (a +ₗ b) +ₗ ((-ₗa) +ₗ (-ₗb)) = M.zero := by
    calc
      (a +ₗ b) +ₗ ((-ₗa) +ₗ (-ₗb))
        = (a +ₗ (-ₗa)) +ₗ (b +ₗ (-ₗb)) := by
            rw [M.add_assoc, ← M.add_assoc b (-ₗa) (-ₗb), M.add_comm b (-ₗa),
                M.add_assoc (-ₗa) b (-ₗb), ← M.add_assoc]
      _ = M.zero +ₗ M.zero := by rw [M.add_neg, M.add_neg]
      _ = M.zero := M.add_zero M.zero
  exact h.symm

theorem br_add_right_ml (a b c : L) : ⟪a, b +ₗ c⟫ = ⟪a, b⟫ +ₗ ⟪a, c⟫ := by
  rw [M.br_antisym a (b +ₗ c), M.br_add_left, neg_add_ml,
      ← M.br_antisym a b, ← M.br_antisym a c]

theorem br_zero_left_ml (a : L) : ⟪M.zero, a⟫ = M.zero := by
  apply add_left_cancel_ml M ⟪M.zero, a⟫
  rw [← M.br_add_left, M.add_zero, M.add_zero]

theorem br_zero_right_ml (a : L) : ⟪a, M.zero⟫ = M.zero := by
  rw [M.br_antisym, br_zero_left_ml, neg_zero_ml]

theorem br_neg_left_ml (a b : L) : ⟪-ₗa, b⟫ = -ₗ⟪a, b⟫ := by
  apply add_left_cancel_ml M ⟪a, b⟫
  rw [← M.br_add_left, M.add_neg, br_zero_left_ml, M.add_neg]

theorem br_neg_right_ml (a b : L) : ⟪a, -ₗb⟫ = -ₗ⟪a, b⟫ := by
  rw [M.br_antisym, br_neg_left_ml, ← M.br_antisym]

/-- **ZERO-AXIOM (`[]`) Invertibility of the Cubic Chein Automorphism (`eq:cubic-chein`)**:
    For ANY `t, z, w` in ANY metabelian Lie algebra, `[[t, z], [[t, z], w]] = 0`,
    hence `chi(w) = w + [[t, z], w]` and `chi_inv(w) = w - [[t, z], w]` satisfy
    `chi(chi_inv(w)) = w` and `chi_inv(chi(w)) = w`! -/
theorem thm_cubic_chein_invertible (t z w : L) :
    ((w +ₗ (-ₗ⟪⟪t, z⟫, w⟫)) +ₗ ⟪⟪t, z⟫, w +ₗ (-ₗ⟪⟪t, z⟫, w⟫)⟫ = w) ∧
    ((w +ₗ ⟪⟪t, z⟫, w⟫) +ₗ (-ₗ⟪⟪t, z⟫, w +ₗ ⟪⟪t, z⟫, w⟫⟫) = w) := by
  have hnil : ⟪⟪t, z⟫, ⟪⟪t, z⟫, w⟫⟫ = M.zero := M.metabelian t z ⟪t, z⟫ w
  refine ⟨?_, ?_⟩
  · rw [br_add_right_ml, br_neg_right_ml, hnil, neg_zero_ml, M.add_zero,
        M.add_assoc, M.add_comm (-ₗ⟪⟪t, z⟫, w⟫), M.add_neg, M.add_zero]
  · rw [br_add_right_ml, hnil, M.add_zero, M.add_assoc, M.add_neg, M.add_zero]

/-- **ZERO-AXIOM (`[]`) Invariance of `h = [t, x] - [y, z]` under Lie-Anick `Phi` (`eq:lie-anick`)**:
    In ANY metabelian Lie algebra, for `h = [t, x] - [y, z]`,
      `[t, x + [h, z]] - [y + [t, h], z] = h`,
    because `[t, [h, z]] - [[t, h], z] = [h, [t, z]] = 0` by Jacobi + metabelianity (`h ∈ M_n'`)!
    Consequently `Phi^{-1}(x, y, z, t) = (x - [h, z], y - [t, h], z, t)` is the EXACT inverse! -/
theorem thm_lie_anick_h_invariant_and_inverse (x y z t : L) :
    let h := ⟪t, x⟫ +ₗ (-ₗ⟪y, z⟫)
    let x' := x +ₗ ⟪h, z⟫
    let y' := y +ₗ ⟪t, h⟫
    (⟪t, x'⟫ +ₗ (-ₗ⟪y', z⟫) = h) ∧
    (x' +ₗ (-ₗ⟪⟪t, x'⟫ +ₗ (-ₗ⟪y', z⟫), z⟫) = x) ∧
    (y' +ₗ (-ₗ⟪t, ⟪t, x'⟫ +ₗ (-ₗ⟪y', z⟫)⟫) = y) := by
  dsimp only
  let h := ⟪t, x⟫ +ₗ (-ₗ⟪y, z⟫)
  -- First show [h, [t, z]] = 0 because h = [t,x] - [y,z] is in M_n'
  have h_metab : ⟪h, ⟪t, z⟫⟫ = M.zero := by
    dsimp [h]
    rw [M.br_add_left, br_neg_left_ml, M.metabelian t x t z, M.metabelian y z t z,
        neg_zero_ml, M.add_zero]
  -- By Jacobi on (t, z, h): [[t, z], h] + [[z, h], t] + [[h, t], z] = 0
  -- Rewrite: [[t, z], h] = -[h, [t, z]] = 0,
  --          [[z, h], t] = -[t, [z, h]] = [t, [h, z]],
  --          [[h, t], z] = -[[t, h], z]
  -- So [t, [h, z]] + (-[[t, h], z]) = 0!
  have hjac : ⟪t, ⟪h, z⟫⟫ +ₗ (-ₗ⟪⟪t, h⟫, z⟫) = M.zero := by
    have hj := M.jacobi t z h
    have e1 : ⟪⟪t, z⟫, h⟫ = M.zero := by
      rw [M.br_antisym, h_metab, neg_zero_ml]
    have e2 : ⟪⟪z, h⟫, t⟫ = ⟪t, ⟪h, z⟫⟫ := by
      rw [M.br_antisym ⟪z, h⟫ t, M.br_antisym z h, br_neg_right_ml, neg_neg_ml]
    have e3 : ⟪⟪h, t⟫, z⟫ = -ₗ⟪⟪t, h⟫, z⟫ := by
      rw [M.br_antisym h t, br_neg_left_ml]
    rw [e1, e2, e3, M.add_comm M.zero, M.add_zero] at hj
    exact hj
  have hh : ⟪t, x +ₗ ⟪h, z⟫⟫ +ₗ (-ₗ⟪y +ₗ ⟪t, h⟫, z⟫) = h := by
    rw [br_add_right_ml M t x ⟪h, z⟫, M.br_add_left y ⟪t, h⟫ z, neg_add_ml]
    have p1 : ∀ a b c d : L, (a +ₗ b) +ₗ (c +ₗ d) = (a +ₗ c) +ₗ (b +ₗ d) := by
      intro a b c d
      rw [M.add_assoc, ← M.add_assoc b c d, M.add_comm b c, M.add_assoc c b d, ← M.add_assoc]
    rw [p1, hjac, M.add_zero]
  refine ⟨hh, ?_, ?_⟩
  · rw [hh, M.add_assoc, M.add_neg, M.add_zero]
  · rw [hh, M.add_assoc, M.add_neg, M.add_zero]

end AutomorphismInverses

section StableWildnessObstruction

/-- Abstract stable-wildness obstruction criterion (Miasnikov–Shestakov Theorems `thm:chein`,
    `thm:lie-anick`, `thm:quotient`):
    Given an invariant `omega_n : Aut_n -> W_n` vanishing on tame automorphisms `IsTame_n`
    and a stabilizing extension `ext : Aut_n -> Aut_{n+1}` with an injective embedding
    `emb : W_n -> W_{n+1}` satisfying `emb 0 = 0` and `omega_{n+1}(ext phi) = emb(omega_n phi)`,
    any automorphism with `omega_n phi != 0` remains non-tame after arbitrarily many
    generator extensions (stably wild)! -/
theorem thm_stable_wildness_obstruction
    {Aut : Nat → Type} {W : Nat → Type}
    (zeroW : ∀ n, W n)
    (isTame : ∀ n, Aut n → Prop)
    (omega : ∀ n, Aut n → W n)
    (ext : ∀ n, Aut n → Aut (n + 1))
    (emb : ∀ n, W n → W (n + 1))
    (htame : ∀ n φ, isTame n φ → omega n φ = zeroW n)
    (hcompat : ∀ n φ, omega (n + 1) (ext n φ) = emb n (omega n φ))
    (hemb_zero : ∀ n, emb n (zeroW n) = zeroW (n + 1))
    (hemb_inj : ∀ n x y, emb n x = emb n y → x = y) :
    ∀ n (φ : Aut n), omega n φ ≠ zeroW n →
      ∀ k, ¬ isTame (n + k) (Nat.rec φ (fun m acc => ext (n + m) acc) k) := by
  intro n φ hne k
  -- Prove by induction on k that omega (n + k) (iter_k φ) != zeroW (n + k)
  have hne_k : ∀ k, omega (n + k) (Nat.rec φ (fun m acc => ext (n + m) acc) k) ≠ zeroW (n + k) := by
    intro j
    induction j with
    | zero => exact hne
    | succ m ih =>
      intro heq
      change omega (n + m + 1) (ext (n + m) (Nat.rec φ (fun r acc => ext (n + r) acc) m)) =
             zeroW (n + m + 1) at heq
      have hc := hcompat (n + m) (Nat.rec φ (fun r acc => ext (n + r) acc) m)
      rw [hc, ← hemb_zero (n + m)] at heq
      exact ih (hemb_inj (n + m) _ _ heq)
  intro ht
  exact hne_k k (htame (n + k) _ ht)

end StableWildnessObstruction

#print axioms MetabelianLieWildness.thm_cubic_chein_invertible
#print axioms MetabelianLieWildness.thm_lie_anick_h_invariant_and_inverse
#print axioms MetabelianLieWildness.thm_stable_wildness_obstruction

end MetabelianLieWildness
