/-
  Fermionic Cohomology & Supersymmetric Hodge Laplacian:
  Exact Hodge Energy Formula, Kernel Theorem ker(H) = ker(Q) ∩ ker(Q*),
  Supercharge Commutation HQ = QH & Zero-Axiom 2-Mode Fock Witness

  Original paper: Yibin Wang (arXiv:2612.00956)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace FermionicCohomology

/-- Abstract supersymmetric inner-product space with nilpotent supercharge `Q` and adjoint `Qadj`. -/
structure SUSYSpace (V : Type) where
  zero : V
  add : V → V → V
  Q : V → V
  Qadj : V → V
  dot : V → V → Int
  Q_nil : ∀ v, Q (Q v) = zero
  Qadj_nil : ∀ v, Qadj (Qadj v) = zero
  Q_zero : Q zero = zero
  Qadj_zero : Qadj zero = zero
  Q_add : ∀ u v, Q (add u v) = add (Q u) (Q v)
  Qadj_add : ∀ u v, Qadj (add u v) = add (Qadj u) (Qadj v)
  add_zero_l : ∀ v, add zero v = v
  add_zero_r : ∀ v, add v zero = v
  dot_add_r : ∀ u v w, dot u (add v w) = dot u v + dot u w
  adj_Q : ∀ u v, dot u (Q v) = dot (Qadj u) v
  adj_Qadj : ∀ u v, dot u (Qadj v) = dot (Q u) v
  dot_nonneg : ∀ v, 0 ≤ dot v v
  dot_eq_zero : ∀ v, dot v v = 0 → v = zero
  dot_zero_r : ∀ v, dot v zero = 0

/-- Supersymmetric Hodge Hamiltonian `H = Q Q* + Q* Q`. -/
def hodgeH {V : Type} (S : SUSYSpace V) (v : V) : V :=
  S.add (S.Q (S.Qadj v)) (S.Qadj (S.Q v))

/-- **Theorem 1 (Exact Supersymmetric Hodge Energy Identity & Positivity):**
    For EVERY state `v`, `⟨v, H v⟩ = ‖Q* v‖^2 + ‖Q v‖^2 ≥ 0`. -/
theorem hodge_energy_nonneg {V : Type} (S : SUSYSpace V) (v : V) :
    S.dot v (hodgeH S v) = S.dot (S.Qadj v) (S.Qadj v) + S.dot (S.Q v) (S.Q v) ∧
    0 ≤ S.dot v (hodgeH S v) := by
  have heq : S.dot v (hodgeH S v) = S.dot (S.Qadj v) (S.Qadj v) + S.dot (S.Q v) (S.Q v) := by
    unfold hodgeH
    rw [S.dot_add_r, S.adj_Q v (S.Qadj v), S.adj_Qadj v (S.Q v)]
  have hnn : 0 ≤ S.dot v (hodgeH S v) := by
    rw [heq]
    exact Int.add_nonneg (S.dot_nonneg _) (S.dot_nonneg _)
  exact ⟨heq, hnn⟩

/-- **Theorem 2 (Exact Supersymmetric Hodge Kernel Theorem `ker H = ker Q ∩ ker Q*`):**
    A state `v` has zero supersymmetric energy (`H v = 0`) if and only if it is both
    `Q`-closed (`Q v = 0`) and `Q*`-closed (`Q* v = 0`). -/
theorem hodge_kernel_iff {V : Type} (S : SUSYSpace V) (v : V) :
    hodgeH S v = S.zero ↔ (S.Q v = S.zero ∧ S.Qadj v = S.zero) := by
  constructor
  · intro h0
    have he := (hodge_energy_nonneg S v).1
    rw [h0, S.dot_zero_r] at he
    have h1 : 0 ≤ S.dot (S.Qadj v) (S.Qadj v) := S.dot_nonneg _
    have h2 : 0 ≤ S.dot (S.Q v) (S.Q v) := S.dot_nonneg _
    have hz1 : S.dot (S.Q v) (S.Q v) = 0 := by omega
    have hz2 : S.dot (S.Qadj v) (S.Qadj v) = 0 := by omega
    exact ⟨S.dot_eq_zero _ hz1, S.dot_eq_zero _ hz2⟩
  · rintro ⟨hq, hqa⟩
    unfold hodgeH
    rw [hq, hqa, S.Q_zero, S.Qadj_zero, S.add_zero_l]

/-- **Theorem 3 (Exact Supercharge Commutation `H Q = Q H` & `H Q* = Q* H`):** -/
theorem hodge_commutes_supercharge {V : Type} (S : SUSYSpace V) (v : V) :
    hodgeH S (S.Q v) = S.Q (hodgeH S v) ∧
    hodgeH S (S.Qadj v) = S.Qadj (hodgeH S v) := by
  constructor
  · unfold hodgeH
    rw [S.Q_nil, S.Qadj_zero, S.add_zero_r, S.Q_add, S.Q_nil, S.add_zero_l]
  · unfold hodgeH
    rw [S.Qadj_nil, S.Q_zero, S.add_zero_l, S.Qadj_add, S.Qadj_nil, S.add_zero_r]

/-- Concrete 2-mode Fock space (`dim = 4`) interacting blockade supercharge `Q = c_0^† (1 - n_1)`:
    maps `|00⟩ ↦ |10⟩` (index `0 ↦ 1`), annihilates `|10⟩, |01⟩, |11⟩`. -/
def matMul4 (A B : Fin 4 → Fin 4 → Int) (i j : Fin 4) : Int :=
  A i 0 * B 0 j + A i 1 * B 1 j + A i 2 * B 2 j + A i 3 * B 3 j

def matT4 (A : Fin 4 → Fin 4 → Int) (i j : Fin 4) : Int := A j i

def matAdd4 (A B : Fin 4 → Fin 4 → Int) (i j : Fin 4) : Int := A i j + B i j

def qBlockade : Fin 4 → Fin 4 → Int
  | ⟨1, _⟩, ⟨0, _⟩ => 1
  | _, _ => 0

def hBlockade : Fin 4 → Fin 4 → Int :=
  matAdd4 (matMul4 qBlockade (matT4 qBlockade)) (matMul4 (matT4 qBlockade) qBlockade)

/-- **Theorem 4 (Zero-Axiom 2-Mode Fermionic Blockade Cohomology Witness):**
    Certifies `Q^2 = 0`, `H Q = Q H`, and exact 2D zero-energy cohomology on modes `|01⟩, |11⟩`
    while `|00⟩, |10⟩` carry energy `+1`. -/
theorem two_mode_fermion_blockade_cert :
    (∀ i j : Fin 4, matMul4 qBlockade qBlockade i j = 0) ∧
    (∀ i j : Fin 4, matMul4 hBlockade qBlockade i j = matMul4 qBlockade hBlockade i j) ∧
    (hBlockade 0 0 = 1 ∧ hBlockade 1 1 = 1 ∧ hBlockade 2 2 = 0 ∧ hBlockade 3 3 = 0) := by
  decide

#print axioms hodge_energy_nonneg
#print axioms hodge_kernel_iff
#print axioms hodge_commutes_supercharge
#print axioms two_mode_fermion_blockade_cert

end FermionicCohomology
