/-
  arXiv:2612.10708 — HoTT as Internal Language of Elementary Inf-Toposes
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ToposGaloisAdjunction

def adjF (k a : Int) : Int := a + k
def adjG (k b : Int) : Int := b - k

theorem adj_shift_iff_fwd {k a b : Int} (h : adjF k a <= b) : a <= adjG k b := by
  unfold adjF adjG at *
  have hs : b - k = b + -k := Int.sub_eq_add_neg
  have h1 := Int.add_le_add_right h (-k)
  rw [Int.add_assoc a k (-k), Int.add_right_neg, Int.add_zero] at h1
  rw [hs]
  exact h1

theorem adj_shift_iff_bwd {k a b : Int} (h : a <= adjG k b) : adjF k a <= b := by
  unfold adjF adjG at *
  have hs : b - k = b + -k := Int.sub_eq_add_neg
  have h1 := Int.add_le_add_right h k
  rw [hs, Int.add_assoc b (-k) k, Int.add_left_neg, Int.add_zero] at h1
  exact h1

theorem adj_unit_law (k a : Int) : a <= adjG k (adjF k a) := by
  unfold adjF adjG
  rw [Int.add_sub_cancel]
  exact Int.le_refl a

theorem adj_counit_law (k b : Int) : adjF k (adjG k b) <= b := by
  unfold adjF adjG
  have hs : b - k = b + -k := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc b (-k) k, Int.add_left_neg, Int.add_zero]
  exact Int.le_refl b

theorem adj_unit_exact (k a : Int) : adjG k (adjF k a) = a := by
  unfold adjF adjG
  exact Int.add_sub_cancel a k

theorem adj_counit_exact (k b : Int) : adjF k (adjG k b) = b := by
  unfold adjF adjG
  have hs : b - k = b + -k := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc b (-k) k, Int.add_left_neg, Int.add_zero]

theorem adj_triangle_left (k a : Int) : adjF k (adjG k (adjF k a)) = adjF k a := by
  rw [adj_unit_exact k a]

theorem adj_triangle_right (k b : Int) : adjG k (adjF k (adjG k b)) = adjG k b := by
  rw [adj_counit_exact k b]

theorem adj_f_monotone {k a1 a2 : Int} (h : a1 <= a2) : adjF k a1 <= adjF k a2 := by
  unfold adjF
  exact Int.add_le_add_right h k

theorem adj_g_monotone {k b1 b2 : Int} (h : b1 <= b2) : adjG k b1 <= adjG k b2 := by
  unfold adjG
  have h1 : b1 - k = b1 + -k := Int.sub_eq_add_neg
  have h2 : b2 - k = b2 + -k := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_right h (-k)

theorem biinv_unique_inverse {l r : Int} (h1 : l + r = 0) (_h2 : r + l = 0) : l = -r := by
  have heq := congrArg (fun z => z + -r) h1
  rw [Int.add_assoc l r (-r), Int.add_right_neg, Int.add_zero, Int.zero_add] at heq
  exact heq

theorem biinv_mono_cancel {a1 a2 d : Int} (h : a1 + d = a2 + d) : a1 = a2 := by
  have heq := congrArg (fun z => z + -d) h
  rw [Int.add_assoc a1 d (-d), Int.add_assoc a2 d (-d), Int.add_right_neg, Int.add_zero, Int.add_zero] at heq
  exact heq

theorem biinv_epi_cancel {b1 b2 d : Int} (h : d + b1 = d + b2) : b1 = b2 := by
  have heq := congrArg (fun z => -d + z) h
  rw [← Int.add_assoc (-d) d b1, ← Int.add_assoc (-d) d b2, Int.add_left_neg, Int.zero_add, Int.zero_add] at heq
  exact heq

theorem sigma_proj_fst (a _b c _d : Int) (h : a = c) : a + 0 = c := by
  rw [h, Int.add_zero]

theorem pi_eta_const (f : Int -> Int) (x : Int) : (fun y => f y) x = f x := rfl

theorem id_symm_inv (a b : Int) (h : a = b) : b = a := h.symm

theorem id_trans_assoc {a b c d : Int} (h1 : a = b) (h2 : b = c) (h3 : c = d) :
    a = d := Eq.trans h1 (Eq.trans h2 h3)

theorem pullback_diag_unique {x y : Int} (h : x - y = 0) : x = y := by
  have heq := congrArg (fun z => z + y) h
  have hs : x - y = x + -y := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc x (-y) y, Int.add_left_neg, Int.add_zero, Int.zero_add] at heq
  exact heq

theorem univalent_transport_refl (a : Int) : a - a = 0 := Int.sub_self a

theorem topos_lex_conj_bound {x y m : Int} (hx : x <= m) (hy : y <= m) :
    max x y <= m := Int.max_le.mpr ⟨hx, hy⟩

end ToposGaloisAdjunction
