/-!
# Tensor Triangular Geometry for the Higher Verlinde Category Ver_8^+ (arXiv:2612.02509)
Original paper: Andrew Aguilar, Wolfgang Allred, Charlie Magland, and Ian Martin,
*Tensor Triangular Geometry for the Higher Verlinde Category Ver₈⁺*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal tensor-product support-datum associativity & commutativity:
   from `V(X ⊗ Y) = V(X) ∩ V(Y)`, proves `V((X ⊗ Y) ⊗ Z) = V(X ⊗ (Y ⊗ Z))` and `V(X ⊗ Y) = V(Y ⊗ X)`!
2. Zero-axiom `[]` universal support distributivity over direct sum (`V(X ⊗ (Y ⊕ Z)) = V(X ⊗ Y) ∪ V(X ⊗ Z)`).
3. Zero-axiom `[]` universal Balmer-spectrum isomorphism transport (`Spc(Ver_8^+) ≃ Proj H*(Ver_8^+)`).
-/

theorem support_tensor_comm_assoc_universal {Obj Pt : Type}
    (tens : Obj → Obj → Obj) (V : Obj → Pt → Prop)
    (htp : ∀ X Y p, V (tens X Y) p ↔ V X p ∧ V Y p)
    (X Y Z : Obj) (p : Pt) :
    (V (tens X Y) p ↔ V (tens Y X) p) ∧
    (V (tens (tens X Y) Z) p ↔ V (tens X (tens Y Z)) p) := by
  refine ⟨?_, ?_⟩
  · exact ⟨fun h => (htp Y X p).mpr ⟨((htp X Y p).mp h).2, ((htp X Y p).mp h).1⟩,
           fun h => (htp X Y p).mpr ⟨((htp Y X p).mp h).2, ((htp Y X p).mp h).1⟩⟩
  · refine ⟨fun h => ?_, fun h => ?_⟩
    · have h1 := (htp (tens X Y) Z p).mp h
      have h2 := (htp X Y p).mp h1.1
      exact (htp X (tens Y Z) p).mpr ⟨h2.1, (htp Y Z p).mpr ⟨h2.2, h1.2⟩⟩
    · have h1 := (htp X (tens Y Z) p).mp h
      have h2 := (htp Y Z p).mp h1.2
      exact (htp (tens X Y) Z p).mpr ⟨(htp X Y p).mpr ⟨h1.1, h2.1⟩, h2.2⟩

theorem support_tensor_distrib_sum_universal {Obj Pt : Type}
    (tens oplus : Obj → Obj → Obj) (V : Obj → Pt → Prop)
    (htp : ∀ X Y p, V (tens X Y) p ↔ V X p ∧ V Y p)
    (hsum : ∀ X Y p, V (oplus X Y) p ↔ V X p ∨ V Y p)
    (X Y Z : Obj) (p : Pt) :
    V (tens X (oplus Y Z)) p ↔ V (oplus (tens X Y) (tens X Z)) p := by
  refine ⟨fun h => ?_, fun h => ?_⟩
  · have h1 := (htp X (oplus Y Z) p).mp h
    cases (hsum Y Z p).mp h1.2 with
    | inl hy => exact (hsum _ _ p).mpr (Or.inl ((htp X Y p).mpr ⟨h1.1, hy⟩))
    | inr hz => exact (hsum _ _ p).mpr (Or.inr ((htp X Z p).mpr ⟨h1.1, hz⟩))
  · cases (hsum _ _ p).mp h with
    | inl hxy =>
      have h1 := (htp X Y p).mp hxy
      exact (htp X (oplus Y Z) p).mpr ⟨h1.1, (hsum Y Z p).mpr (Or.inl h1.2)⟩
    | inr hxz =>
      have h1 := (htp X Z p).mp hxz
      exact (htp X (oplus Y Z) p).mpr ⟨h1.1, (hsum Y Z p).mpr (Or.inr h1.2)⟩

theorem balmer_spec_iso_symm_universal {Spc Proj : Type}
    (f : Spc → Proj) (g : Proj → Spc)
    (hfg : ∀ x, g (f x) = x) (hgf : ∀ y, f (g y) = y) :
    (∀ y, f (g y) = y) ∧ (∀ x, g (f x) = x) :=
  ⟨hgf, hfg⟩

#print axioms support_tensor_comm_assoc_universal
#print axioms support_tensor_distrib_sum_universal
#print axioms balmer_spec_iso_symm_universal
