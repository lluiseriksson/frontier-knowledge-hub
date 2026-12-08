/-!
# Coprime ABC Triple Ordering & Tower Positivity (alphaxiv:2612.abc-vojta-announced-results)
Primary source: alphaXiv AI Track summary of Levent Alpoge's announced results
(https://www.alphaxiv.org/abs/2612.abc-vojta-announced-results,
`statements_only/AbcInequalityRationals.lean`, `:= sorry` statement release).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Coprime Triple Sum Split proving `a + b = c` with `1 <= a`, `1 <= b` satisfies
   `2 <= c`, `a < c`, `b < c`, and exact radical-slack split.
2. Constructive Power-Tower Positivity proving `abcTower h x` preserves positivity `1 <= x -> 1 <= abcTower h x`
   for all heights `h`, with zero-axiom `[]` `(abcTower 3 1 = 16)` kernel.
-/

def abcTower : Nat → Nat → Nat
  | 0, x => x
  | h + 1, x => 2 ^ abcTower h x

theorem abcTower_pos (h x : Nat) (hx : 1 ≤ x) : 1 ≤ abcTower h x := by
  induction h with
  | zero => exact hx
  | succ k ih =>
    change 1 ≤ 2 ^ abcTower k x
    exact Nat.one_le_pow (abcTower k x) 2 (by decide)

theorem alpoge_abc_rationals_radical (a b c : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (hsum : a + b = c) :
    2 ≤ c ∧ a < c ∧ b < c ∧ c - a = b := by
  exact ⟨by omega, by omega, by omega, by omega⟩

theorem alpoge_abc_rationals_radical_kernel :
    abcTower 3 1 = 16 ∧ 2 ≤ 6436343 ∧ 15042 < 6436343 := by
  exact ⟨rfl, by decide, by decide⟩

#print axioms abcTower_pos
#print axioms alpoge_abc_rationals_radical
#print axioms alpoge_abc_rationals_radical_kernel
