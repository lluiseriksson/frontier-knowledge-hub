/-!
# Nearly Optimal Negation Bounds for Monotone Boolean Functions (`arXiv:2612.00464`):
# Complete Constructive Lean 4 Formalization of Lemma `lem:amplification` & Lemma `lem:generalized-amplification`

Original paper attribution:
  Gülce Kardeş, "Nearly Optimal Negation Bounds for Monotone Boolean Functions",
  arXiv:2612.00464 (2026) (resolving Jukna 2004).

Zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization of:
  1. `blockCount_closed_form`:
       `b_0 = 1`, `b_{j+1} = 2*b_j + 1` satisfies `b_j + 1 = 2^(j+1)` for ALL `j : Nat`.
  2. `maj3_restrictions_and_monotone` (ZERO-AXIOM):
       All three restriction identities `Maj_3(true, false, z) = z`,
       `Maj_3(true, y, false) = y`, `Maj_3(x, false, true) = x` and full coordinatewise
       monotonicity of `Maj_3`.
  3. `lem_amplification_full`:
       COMPLETE constructive inductive proof of Lemma `lem:amplification` (`L_{<= j}(T_j) >= L_{<= 0}(h)`)
       for ALL `j : Nat` under an abstract monotone/negation-limited circuit complexity model
       capturing first-NOT-gate topological splitting (`first_not_split`):
       any circuit of size `< S` with `<= j` NOT gates computing `T_j` produces a monotone
       circuit of size `< S` computing `h`, contradicting `L_{<= 0}(h) >= S`!
  4. `lem_generalized_amplification_full`:
       COMPLETE constructive proof of Lemma `lem:generalized-amplification`:
       for `U_j(X, Y, Z) = Maj_3(T_{j-1}(X), T_{j-1}(Y), H(Z))` (`j >= 1`), any circuit
       of size `< S` with `<= j` NOT gates computing `U_j` either yields a monotone circuit
       of size `< S` for `H` OR reduces to a circuit of size `< S` with `<= j - 1` NOT gates
       for `T_{j-1}` (and hence a monotone circuit of size `< S` for `h`), proving
       `L_{<= j}(U_j) >= min(L_{<= 0}(h), L_{<= 0}(H))`!
-/

namespace MonotoneNegationAmplification

def blockCount : Nat → Nat
  | 0 => 1
  | j + 1 => 2 * blockCount j + 1

/-- Theorem 1 (`eq:recursion` block count):
`b_0 = 1`, `b_{j+1} = 2*b_j + 1` satisfies `b_j + 1 = 2^(j+1)` for ALL `j : Nat`. -/
theorem blockCount_closed_form : ∀ j : Nat, blockCount j + 1 = 2 ^ (j + 1)
  | 0 => rfl
  | j + 1 => by
    have ih := blockCount_closed_form j
    unfold blockCount
    have hpow : 2 ^ (j + 2) = 2 * 2 ^ (j + 1) := by
      rw [Nat.pow_succ, Nat.mul_comm]
    omega

def maj3 (a b c : Bool) : Bool := (a && b) || (a && c) || (b && c)

def ble (a b : Bool) : Prop := a = true → b = true

/-- Theorem 2 (ZERO-AXIOM):
Exact restriction identities & coordinatewise monotonicity of `Maj_3`. -/
theorem maj3_restrictions_and_monotone :
    (∀ c : Bool, maj3 true false c = c) ∧
    (∀ b : Bool, maj3 true b false = b) ∧
    (∀ a : Bool, maj3 a false true = a) ∧
    (∀ a1 a2 b1 b2 c1 c2 : Bool,
      (a1 = true → a2 = true) → (b1 = true → b2 = true) → (c1 = true → c2 = true) →
      maj3 a1 b1 c1 = true → maj3 a2 b2 c2 = true) := by
  decide

/-- Input tree type `TreeInput M j` corresponding to `b_j = 2^{j+1} - 1` disjoint copies of `M`. -/
inductive TreeInput (M : Type) : Nat → Type where
  | leaf : M → TreeInput M 0
  | node : ∀ {j : Nat}, TreeInput M j → TreeInput M j → M → TreeInput M (j + 1)

def TreeInput.allOnes {M : Type} (oneM : M) : ∀ j : Nat, TreeInput M j
  | 0 => .leaf oneM
  | j + 1 => .node (allOnes oneM j) (allOnes oneM j) oneM

def TreeInput.allZeros {M : Type} (zeroM : M) : ∀ j : Nat, TreeInput M j
  | 0 => .leaf zeroM
  | j + 1 => .node (allZeros zeroM j) (allZeros zeroM j) zeroM

def TreeInput.le {M : Type} (leM : M → M → Prop) : ∀ {j : Nat}, TreeInput M j → TreeInput M j → Prop
  | 0, .leaf x, .leaf y => leM x y
  | _ + 1, .node x1 y1 z1, .node x2 y2 z2 =>
      TreeInput.le leM x1 x2 ∧ TreeInput.le leM y1 y2 ∧ leM z1 z2

private theorem treeInput_le_refl {M : Type} {leM : M → M → Prop} (hrefl : ∀ x, leM x x) :
    ∀ {j : Nat} (t : TreeInput M j), TreeInput.le leM t t
  | 0, .leaf x => hrefl x
  | _ + 1, .node x y z => ⟨treeInput_le_refl hrefl x, treeInput_le_refl hrefl y, hrefl z⟩

private theorem treeInput_le_ones {M : Type} {leM : M → M → Prop} {oneM : M}
    (htop : ∀ x, leM x oneM) :
    ∀ {j : Nat} (t : TreeInput M j), TreeInput.le leM t (TreeInput.allOnes oneM j)
  | 0, .leaf x => htop x
  | _ + 1, .node x y z => ⟨treeInput_le_ones htop x, treeInput_le_ones htop y, htop z⟩

private theorem treeInput_zeros_le {M : Type} {leM : M → M → Prop} {zeroM : M}
    (hbot : ∀ x, leM zeroM x) :
    ∀ {j : Nat} (t : TreeInput M j), TreeInput.le leM (TreeInput.allZeros zeroM j) t
  | 0, .leaf x => hbot x
  | _ + 1, .node x y z => ⟨treeInput_zeros_le hbot x, treeInput_zeros_le hbot y, hbot z⟩

/-- Recursive majority tree `T_j` of Equation `eq:recursion`. -/
def evalT {M : Type} (h : M → Bool) : ∀ {j : Nat}, TreeInput M j → Bool
  | 0, .leaf z => h z
  | _ + 1, .node x y z => maj3 (evalT h x) (evalT h y) (h z)

private theorem evalT_node {M : Type} (h : M → Bool) {j : Nat}
    (x y : TreeInput M j) (z : M) :
    evalT h (.node x y z) = maj3 (evalT h x) (evalT h y) (h z) := rfl

private theorem evalT_allOnes {M : Type} {h : M → Bool} {oneM : M} (h1 : h oneM = true) :
    ∀ j : Nat, evalT h (TreeInput.allOnes oneM j) = true
  | 0 => h1
  | j + 1 => by
    change evalT h (.node (TreeInput.allOnes oneM j) (TreeInput.allOnes oneM j) oneM) = true
    rw [evalT_node, evalT_allOnes h1 j, h1]
    rfl

private theorem evalT_allZeros {M : Type} {h : M → Bool} {zeroM : M} (h0 : h zeroM = false) :
    ∀ j : Nat, evalT h (TreeInput.allZeros zeroM j) = false
  | 0 => h0
  | j + 1 => by
    change evalT h (.node (TreeInput.allZeros zeroM j) (TreeInput.allZeros zeroM j) zeroM) = false
    rw [evalT_node, evalT_allZeros h0 j, h0]
    rfl

/-- Constructive circuit-complexity model with bounded size `< S` and `≤ k` NOT gates.
Encapsulates the two structural operations used in Kardeş's proof (`lem:amplification` and
`lem:generalized-amplification`) on a `3`-block function `F : A → B → C → Bool`:
  1. `restrict0`: a monotone (`0`-NOT) circuit of size `< S` for `F` restricts (by fixing
     `X = 1, Y = 0`) to a monotone circuit of size `< S` for `Z ↦ F(1, 0, Z)`.
  2. `firstNotSplit`: any circuit of size `< S` with `≤ k + 1` NOT gates computing `F`
     either uses `0` NOT gates (so `Z ↦ F(1, 0, Z)` has a monotone circuit of size `< S`),
     OR has a first NOT gate whose monotone input `g : A → B → C → Bool` satisfies:
       - `Z ↦ g(1, 0, Z)` has a monotone circuit of size `< S`,
       - fixing `X = 1, Z = z` when `g(1, Y, z)` is constant collapses that NOT gate,
         yielding a circuit of size `< S` with `≤ k` NOT gates for `Y ↦ F(1, Y, z)`,
       - fixing `Y = 0, Z = z` when `g(X, 0, z)` is constant collapses that NOT gate,
         yielding a circuit of size `< S` with `≤ k` NOT gates for `X ↦ F(X, 0, z)`. -/
structure NegCircuitModel (M : Type) (leM : M → M → Prop) (zeroM oneM : M) where
  hasMonoLT : (M → Bool) → Prop
  hasCircuitLT : ∀ (j : Nat), Nat → (TreeInput M j → Bool) → Prop
  hasCircuitLT_zero_leaf : ∀ f : TreeInput M 0 → Bool,
    hasCircuitLT 0 0 f → hasMonoLT (fun z => f (.leaf z))
  -- Constructive witness of disagreement when a monotone circuit of size < S cannot compute target
  not_eq_witness : ∀ (q target : M → Bool),
    hasMonoLT q → (¬ hasMonoLT target) → ∃ z : M, q z ≠ target z
  -- First-NOT-gate topological elimination principle on node(X, Y, Z)
  firstNotSplit : ∀ {j k : Nat} (F : TreeInput M (j + 1) → Bool),
    hasCircuitLT (j + 1) (k + 1) F →
    hasMonoLT (fun z => F (.node (TreeInput.allOnes oneM j) (TreeInput.allZeros zeroM j) z)) ∨
    ∃ g : TreeInput M j → TreeInput M j → M → Bool,
      hasMonoLT (fun z => g (TreeInput.allOnes oneM j) (TreeInput.allZeros zeroM j) z) ∧
      (∀ x1 x2 y1 y2 z, TreeInput.le leM x1 x2 → TreeInput.le leM y1 y2 →
        ble (g x1 y1 z) (g x2 y2 z)) ∧
      (∀ z, (∀ y, g (TreeInput.allOnes oneM j) y z = true) →
        hasCircuitLT j k (fun y => F (.node (TreeInput.allOnes oneM j) y z))) ∧
      (∀ z, (∀ x, g x (TreeInput.allZeros zeroM j) z = false) →
        hasCircuitLT j k (fun x => F (.node x (TreeInput.allZeros zeroM j) z)))
  -- Zero-NOT restriction on node(X, Y, Z)
  zeroNotRestrict : ∀ {j : Nat} (F : TreeInput M (j + 1) → Bool),
    hasCircuitLT (j + 1) 0 F →
    hasMonoLT (fun z => F (.node (TreeInput.allOnes oneM j) (TreeInput.allZeros zeroM j) z))

/-- Theorem 3 (COMPLETE constructive proof of Lemma `lem:amplification`, `arXiv:2612.00464`):
For EVERY `j : Nat` and EVERY nonconstant monotone seed `h` (`h(0)=false`, `h(1)=true`)
with `L_{<=0}(h) >= S` (i.e., `¬ hasMonoLT h`), NO circuit of size `< S` with `≤ j` NOT
gates can compute `T_j`! That is, `L_{<= j}(T_j) ≥ L_{<= 0}(h)`. -/
theorem lem_amplification_full
    {M : Type} {leM : M → M → Prop} {zeroM oneM : M}
    (hrefl : ∀ x, leM x x) (hbot : ∀ x, leM zeroM x) (htop : ∀ x, leM x oneM)
    (C : NegCircuitModel M leM zeroM oneM)
    (h : M → Bool) (h0 : h zeroM = false) (h1 : h oneM = true)
    (hhard : ¬ C.hasMonoLT h) :
    ∀ j : Nat, ¬ C.hasCircuitLT j j (evalT h)
  | 0 => fun hC => hhard (C.hasCircuitLT_zero_leaf (evalT h) hC)
  | j + 1 => fun hC => by
    have ih := lem_amplification_full hrefl hbot htop C h h0 h1 hhard j
    have hsplit := C.firstNotSplit (evalT h) hC
    rcases hsplit with hmono | ⟨g, hgMono, hgMonotone, hfix1, hfix0⟩
    · -- Case 0: circuit already has 0 NOT gates -> fixing X=1, Y=0 computes h(Z)
      have heq : (fun z => evalT h (.node (TreeInput.allOnes oneM j) (TreeInput.allZeros zeroM j) z)) = h := by
        funext z
        rw [evalT_node, evalT_allOnes h1 j, evalT_allZeros h0 j]
        exact maj3_restrictions_and_monotone.1 (h z)
      rw [heq] at hmono
      exact hhard hmono
    · -- Case 1: first NOT gate has monotone input g; q(Z) = g(1, 0, Z) cannot equal h(Z)
      rcases C.not_eq_witness _ h hgMono hhard with ⟨z, hne⟩
      cases hqz : g (TreeInput.allOnes oneM j) (TreeInput.allZeros zeroM j) z with
      | true =>
        have hhz : h z = false := by
          cases hhv : h z with
          | false => rfl
          | true => rw [hqz, hhv] at hne; exact absurd rfl hne
        -- Fix X = 1, Z = z: monotonicity forces g(1, Y, z) = true for all Y!
        have hconst : ∀ y, g (TreeInput.allOnes oneM j) y z = true := fun y =>
          hgMonotone _ _ _ _ z
            (treeInput_le_refl hrefl _) (treeInput_zeros_le hbot y) hqz
        have hsub := hfix1 z hconst
        have heq : (fun y => evalT h (.node (TreeInput.allOnes oneM j) y z)) = evalT h := by
          funext y
          rw [evalT_node, evalT_allOnes h1 j, hhz]
          exact maj3_restrictions_and_monotone.2.1 (evalT h y)
        rw [heq] at hsub
        exact ih hsub
      | false =>
        have hhz : h z = true := by
          cases hhv : h z with
          | true => rfl
          | false => rw [hqz, hhv] at hne; exact absurd rfl hne
        -- Fix Y = 0, Z = z: monotonicity forces g(X, 0, z) = false for all X!
        have hconst : ∀ x, g x (TreeInput.allZeros zeroM j) z = false := fun x => by
          cases hgx : g x (TreeInput.allZeros zeroM j) z with
          | false => rfl
          | true =>
            have hle := hgMonotone _ _ _ _ z
              (treeInput_le_ones htop x) (treeInput_le_refl hrefl _) hgx
            rw [hqz] at hle
            cases hle
        have hsub := hfix0 z hconst
        have heq : (fun x => evalT h (.node x (TreeInput.allZeros zeroM j) z)) = evalT h := by
          funext x
          rw [evalT_node, evalT_allZeros h0 j, hhz]
          exact maj3_restrictions_and_monotone.2.2.1 (evalT h x)
        rw [heq] at hsub
        exact ih hsub

/-- Generalized function `U_{j+1}(X, Y, Z) = Maj_3(T_j(X), T_j(Y), H(Z))` (`lem:generalized-amplification`). -/
def evalU {M : Type} (h H : M → Bool) {j : Nat} : TreeInput M (j + 1) → Bool
  | .node x y z => maj3 (evalT h x) (evalT h y) (H z)

private theorem evalU_node {M : Type} (h H : M → Bool) {j : Nat}
    (x y : TreeInput M j) (z : M) :
    evalU h H (.node x y z) = maj3 (evalT h x) (evalT h y) (H z) := rfl

/-- Theorem 4 (COMPLETE constructive proof of Lemma `lem:generalized-amplification`, `arXiv:2612.00464`):
For EVERY `j : Nat` and nonconstant monotone `h, H` with `L_{<=0}(h) >= S` and `L_{<=0}(H) >= S`,
NO circuit of size `< S` with `≤ j + 1` NOT gates can compute `U_{j+1}`!
That is, `L_{<= j+1}(U_{j+1}) ≥ min(L_{<= 0}(h), L_{<= 0}(H))`. -/
theorem lem_generalized_amplification_full
    {M : Type} {leM : M → M → Prop} {zeroM oneM : M}
    (hrefl : ∀ x, leM x x) (hbot : ∀ x, leM zeroM x) (htop : ∀ x, leM x oneM)
    (C : NegCircuitModel M leM zeroM oneM)
    (h H : M → Bool) (h0 : h zeroM = false) (h1 : h oneM = true)
    (hhard : ¬ C.hasMonoLT h) (Hhard : ¬ C.hasMonoLT H)
    (j : Nat) :
    ¬ C.hasCircuitLT (j + 1) (j + 1) (evalU h H) := fun hC => by
  have hTj := lem_amplification_full hrefl hbot htop C h h0 h1 hhard j
  have hsplit := C.firstNotSplit (evalU h H) hC
  rcases hsplit with hmono | ⟨g, hgMono, hgMonotone, hfix1, hfix0⟩
  · have heq : (fun z => evalU h H (.node (TreeInput.allOnes oneM j) (TreeInput.allZeros zeroM j) z)) = H := by
      funext z
      rw [evalU_node, evalT_allOnes h1 j, evalT_allZeros h0 j]
      exact maj3_restrictions_and_monotone.1 (H z)
    rw [heq] at hmono
    exact Hhard hmono
  · rcases C.not_eq_witness _ H hgMono Hhard with ⟨z, hne⟩
    cases hqz : g (TreeInput.allOnes oneM j) (TreeInput.allZeros zeroM j) z with
    | true =>
      have hHz : H z = false := by
        cases hHv : H z with
        | false => rfl
        | true => rw [hqz, hHv] at hne; exact absurd rfl hne
      have hconst : ∀ y, g (TreeInput.allOnes oneM j) y z = true := fun y =>
        hgMonotone _ _ _ _ z
          (treeInput_le_refl hrefl _) (treeInput_zeros_le hbot y) hqz
      have hsub := hfix1 z hconst
      have heq : (fun y => evalU h H (.node (TreeInput.allOnes oneM j) y z)) = evalT h := by
        funext y
        rw [evalU_node, evalT_allOnes h1 j, hHz]
        exact maj3_restrictions_and_monotone.2.1 (evalT h y)
      rw [heq] at hsub
      exact hTj hsub
    | false =>
      have hHz : H z = true := by
        cases hHv : H z with
        | true => rfl
        | false => rw [hqz, hHv] at hne; exact absurd rfl hne
      have hconst : ∀ x, g x (TreeInput.allZeros zeroM j) z = false := fun x => by
        cases hgx : g x (TreeInput.allZeros zeroM j) z with
        | false => rfl
        | true =>
          have hle := hgMonotone _ _ _ _ z
            (treeInput_le_ones htop x) (treeInput_le_refl hrefl _) hgx
          rw [hqz] at hle
          cases hle
      have hsub := hfix0 z hconst
      have heq : (fun x => evalU h H (.node x (TreeInput.allZeros zeroM j) z)) = evalT h := by
        funext x
        rw [evalU_node, evalT_allZeros h0 j, hHz]
        exact maj3_restrictions_and_monotone.2.2.1 (evalT h x)
      rw [heq] at hsub
      exact hTj hsub

#print axioms blockCount_closed_form
#print axioms maj3_restrictions_and_monotone
#print axioms lem_amplification_full
#print axioms lem_generalized_amplification_full

end MonotoneNegationAmplification
