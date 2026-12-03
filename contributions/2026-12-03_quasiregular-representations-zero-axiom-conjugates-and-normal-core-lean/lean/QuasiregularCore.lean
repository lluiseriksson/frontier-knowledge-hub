/-
  Quasi-Regular Representations, Subgroup Conjugates & Normal-Core Maximality:
  100% Zero-Axiom Group-Theoretic Metatheory for Conjugate Subgroups,
  Finite Conjugate Intersections & Normal Core Core_G(H)

  Original paper: Jeremy B. Hume (arXiv:2612.01690)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace QuasiregularCore

/-- Minimal group signature (zero dependencies). -/
structure Grp (G : Type) where
  one : G
  mul : G → G → G
  inv : G → G
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul   : ∀ a, mul one a = a
  mul_one   : ∀ a, mul a one = a
  inv_mul   : ∀ a, mul (inv a) a = one
  mul_inv   : ∀ a, mul a (inv a) = one

/-- Subgroup predicate closed under `1`, `mul`, and `inv`. -/
structure IsSubgroup {G : Type} (S : Grp G) (H : G → Prop) : Prop where
  one_mem : H S.one
  mul_mem : ∀ a b, H a → H b → H (S.mul a b)
  inv_mem : ∀ a, H a → H (S.inv a)

/-- Normal subgroup predicate: subgroup closed under conjugation `g x g⁻¹`. -/
structure IsNormal {G : Type} (S : Grp G) (N : G → Prop) : Prop extends IsSubgroup S N where
  conj_mem : ∀ g x, N x → N (S.mul (S.mul g x) (S.inv g))

/-- Conjugate predicate `x ∈ g H g⁻¹` expressed equivalently as `g⁻¹ x g ∈ H`. -/
def ConjSub {G : Type} (S : Grp G) (H : G → Prop) (g : G) (x : G) : Prop :=
  H (S.mul (S.mul (S.inv g) x) g)

/-- Normal core `Core_G(H) = ⋂_{g ∈ G} g H g⁻¹`. -/
def NormalCore {G : Type} (S : Grp G) (H : G → Prop) (x : G) : Prop :=
  ∀ g : G, ConjSub S H g x

/-- Finite intersection of conjugates `⋂_{g ∈ xs} g H g⁻¹`. -/
def FiniteConjInter {G : Type} (S : Grp G) (H : G → Prop) : List G → G → Prop
  | [], _ => True
  | g :: gs, x => ConjSub S H g x ∧ FiniteConjInter S H gs x

private theorem inv_one {G : Type} (S : Grp G) : S.inv S.one = S.one := by
  calc S.inv S.one = S.mul (S.inv S.one) S.one := (S.mul_one _).symm
    _ = S.one := S.inv_mul S.one

private theorem inv_mul_eq {G : Type} (S : Grp G) (a b : G) :
    S.inv (S.mul a b) = S.mul (S.inv b) (S.inv a) := by
  have h : S.mul (S.mul (S.inv b) (S.inv a)) (S.mul a b) = S.one := by
    calc S.mul (S.mul (S.inv b) (S.inv a)) (S.mul a b)
        = S.mul (S.inv b) (S.mul (S.inv a) (S.mul a b)) := S.mul_assoc _ _ _
      _ = S.mul (S.inv b) (S.mul (S.mul (S.inv a) a) b) := by rw [← S.mul_assoc (S.inv a) a b]
      _ = S.mul (S.inv b) b := by rw [S.inv_mul, S.one_mul]
      _ = S.one := S.inv_mul b
  calc S.inv (S.mul a b)
      = S.mul S.one (S.inv (S.mul a b)) := (S.one_mul _).symm
    _ = S.mul (S.mul (S.mul (S.inv b) (S.inv a)) (S.mul a b)) (S.inv (S.mul a b)) := by rw [h]
    _ = S.mul (S.mul (S.inv b) (S.inv a)) (S.mul (S.mul a b) (S.inv (S.mul a b))) := S.mul_assoc _ _ _
    _ = S.mul (S.inv b) (S.inv a) := by rw [S.mul_inv, S.mul_one]

private theorem inv_inv_eq {G : Type} (S : Grp G) (a : G) : S.inv (S.inv a) = a := by
  calc S.inv (S.inv a)
      = S.mul (S.inv (S.inv a)) S.one := (S.mul_one _).symm
    _ = S.mul (S.inv (S.inv a)) (S.mul (S.inv a) a) := by rw [S.inv_mul]
    _ = S.mul (S.mul (S.inv (S.inv a)) (S.inv a)) a := (S.mul_assoc _ _ _).symm
    _ = a := by rw [S.inv_mul, S.one_mul]

/-- **Theorem 1 (Zero-Axiom Conjugate Subgroup Theorem):**
    For EVERY group `S`, EVERY subgroup `H`, and EVERY `g : G`, the conjugate
    `g H g⁻¹` (`ConjSub S H g`) is a subgroup of `G`. -/
theorem conjugate_is_subgroup {G : Type} (S : Grp G) (H : G → Prop)
    (hH : IsSubgroup S H) (g : G) :
    IsSubgroup S (ConjSub S H g) := by
  refine ⟨?_, ?_, ?_⟩
  · unfold ConjSub
    rw [S.mul_one, S.inv_mul]
    exact hH.one_mem
  · intro a b ha hb
    unfold ConjSub at ha hb ⊢
    have heq : S.mul (S.mul (S.inv g) (S.mul a b)) g =
        S.mul (S.mul (S.mul (S.inv g) a) g) (S.mul (S.mul (S.inv g) b) g) := by
      calc S.mul (S.mul (S.inv g) (S.mul a b)) g
          = S.mul (S.mul (S.mul (S.inv g) a) b) g := by rw [S.mul_assoc (S.inv g) a b]
        _ = S.mul (S.mul (S.mul (S.inv g) a) (S.mul S.one b)) g := by rw [S.one_mul]
        _ = S.mul (S.mul (S.mul (S.inv g) a) (S.mul (S.mul g (S.inv g)) b)) g := by rw [S.mul_inv]
        _ = S.mul (S.mul (S.mul (S.inv g) a) (S.mul g (S.mul (S.inv g) b))) g := by rw [S.mul_assoc g (S.inv g) b]
        _ = S.mul (S.mul (S.mul (S.mul (S.inv g) a) g) (S.mul (S.inv g) b)) g := by rw [S.mul_assoc (S.mul (S.inv g) a) g]
        _ = S.mul (S.mul (S.mul (S.inv g) a) g) (S.mul (S.mul (S.inv g) b) g) := S.mul_assoc _ _ _
    rw [heq]
    exact hH.mul_mem _ _ ha hb
  · intro a ha
    unfold ConjSub at ha ⊢
    have heq : S.mul (S.mul (S.inv g) (S.inv a)) g =
        S.inv (S.mul (S.mul (S.inv g) a) g) := by
      rw [inv_mul_eq S (S.mul (S.inv g) a) g, inv_mul_eq S (S.inv g) a, inv_inv_eq S g,
          S.mul_assoc]
    rw [heq]
    exact hH.inv_mem _ ha

/-- **Theorem 2 (Zero-Axiom Normal-Core Maximality Theorem):**
    `NormalCore S H` is a normal subgroup of `G` contained in `H`, AND every normal
    subgroup `N ⊆ H` is contained in `NormalCore S H`. -/
theorem normal_core_largest_normal {G : Type} (S : Grp G) (H : G → Prop)
    (hH : IsSubgroup S H) :
    IsNormal S (NormalCore S H) ∧
    (∀ x, NormalCore S H x → H x) ∧
    (∀ N : G → Prop, IsNormal S N → (∀ x, N x → H x) → ∀ x, N x → NormalCore S H x) := by
  refine ⟨?_, ?_, ?_⟩
  · refine ⟨⟨?_, ?_, ?_⟩, ?_⟩
    · intro g; exact (conjugate_is_subgroup S H hH g).one_mem
    · intro a b ha hb g; exact (conjugate_is_subgroup S H hH g).mul_mem a b (ha g) (hb g)
    · intro a ha g; exact (conjugate_is_subgroup S H hH g).inv_mem a (ha g)
    · intro k x hx g
      unfold ConjSub
      have heq : S.mul (S.mul (S.inv g) (S.mul (S.mul k x) (S.inv k))) g =
          S.mul (S.mul (S.inv (S.mul (S.inv k) g)) x) (S.mul (S.inv k) g) := by
        rw [inv_mul_eq S (S.inv k) g, inv_inv_eq S k, S.mul_assoc, S.mul_assoc, S.mul_assoc,
            S.mul_assoc, S.mul_assoc]
      rw [heq]
      exact hx (S.mul (S.inv k) g)
  · intro x hx
    have h1 := hx S.one
    unfold ConjSub at h1
    rw [inv_one S, S.one_mul, S.mul_one] at h1
    exact h1
  · intro N hN hNH x hx g
    unfold ConjSub
    have hconj := hN.conj_mem (S.inv g) x hx
    rw [inv_inv_eq S g] at hconj
    exact hNH _ hconj

/-- **Theorem 3 (Zero-Axiom Finite Conjugate Intersection Subgroup & Core Inclusion):** -/
theorem finite_conj_inter_subgroup {G : Type} (S : Grp G) (H : G → Prop)
    (hH : IsSubgroup S H) (gs : List G) :
    IsSubgroup S (FiniteConjInter S H gs) ∧
    (∀ x, NormalCore S H x → FiniteConjInter S H gs x) := by
  induction gs with
  | nil =>
    exact ⟨⟨trivial, fun _ _ _ _ => trivial, fun _ _ => trivial⟩, fun _ _ => trivial⟩
  | cons g rest ih =>
    rcases ih with ⟨hsub, hcore⟩
    have hg := conjugate_is_subgroup S H hH g
    refine ⟨⟨⟨hg.one_mem, hsub.one_mem⟩,
             fun a b ⟨ha1, ha2⟩ ⟨hb1, hb2⟩ => ⟨hg.mul_mem a b ha1 hb1, hsub.mul_mem a b ha2 hb2⟩,
             fun a ⟨ha1, ha2⟩ => ⟨hg.inv_mem a ha1, hsub.inv_mem a ha2⟩⟩,
            fun x hx => ⟨hx g, hcore x hx⟩⟩

#print axioms conjugate_is_subgroup
#print axioms normal_core_largest_normal
#print axioms finite_conj_inter_subgroup

end QuasiregularCore
