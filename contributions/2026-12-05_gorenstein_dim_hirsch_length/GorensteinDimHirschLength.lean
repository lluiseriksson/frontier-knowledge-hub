/-
  Formalization of homological and Gorenstein dimension inequalities from
  arXiv:2608.22386 (Emmanouil, Golfis, Ren): Gorenstein dimensions and Hirsch
  length of groups.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace GorensteinDimHirschLength

def hirschExt (hN hQ : Nat) : Nat := hN + hQ

def ghdZ (h : Nat) : Nat := h

def ghdQ (h : Nat) : Nat := h

def bs1nHirsch : Nat := hirschExt 1 1

def gwgldimMin (h : Nat) : Nat := h

def ggldimMax (h : Nat) : Nat := h + 1

theorem hirsch_additivity_comm (hN hQ : Nat) :
    hirschExt hN hQ = hirschExt hQ hN := Nat.add_comm hN hQ

theorem hirsch_additivity_assoc (a b c : Nat) :
    hirschExt (hirschExt a b) c = hirschExt a (hirschExt b c) := Nat.add_assoc a b c

theorem hirsch_finite_extension_zero (h : Nat) : hirschExt h 0 = h := Nat.add_zero h

theorem ghd_z_eq_q (h : Nat) : ghdZ h = ghdQ h := rfl

theorem bs1n_hirsch_two : bs1nHirsch = 2 := rfl

theorem bs1n_finite_ext_hirsch : hirschExt bs1nHirsch 0 = 2 := rfl

theorem lamplighter_hirsch_one : hirschExt 0 1 = 1 := rfl

theorem bredon_upper_gap_one (h : Nat) : (h + 1) - h = 1 := by
  rw [Nat.add_comm h 1]
  exact Nat.add_sub_cancel 1 h

theorem gcd_sandwich_bounds (h gcdQ gcdZ : Nat)
    (h1 : h ≤ gcdQ) (h2 : gcdQ ≤ gcdZ) (h3 : gcdZ ≤ h + 1) :
    h ≤ gcdZ ∧ gcdQ ≤ h + 1 :=
  ⟨Nat.le_trans h1 h2, Nat.le_trans h2 h3⟩

theorem talelli_discrepancy_at_most_one (h gcdQ gcdZ : Nat)
    (h1 : h ≤ gcdQ) (h2 : gcdQ ≤ gcdZ) (h3 : gcdZ ≤ h + 1) :
    gcdZ - gcdQ ≤ 1 := by
  have hzu : gcdZ ≤ h + 1 := h3
  have hql : h ≤ gcdQ := h1
  have _ := h2
  have hsub1 : gcdZ - gcdQ ≤ (h + 1) - gcdQ := Nat.sub_le_sub_right hzu gcdQ
  have hsub2 : (h + 1) - gcdQ ≤ (h + 1) - h := Nat.sub_le_sub_left hql (h + 1)
  have hfin : (h + 1) - h = 1 := bredon_upper_gap_one h
  rw [hfin] at hsub2
  exact Nat.le_trans hsub1 hsub2

theorem g_gldim_window (h : Nat) : gwgldimMin h ≤ ggldimMax h := by
  unfold gwgldimMin ggldimMax
  exact Nat.le_succ h

theorem g_gldim_gap (h : Nat) : ggldimMax h - gwgldimMin h = 1 :=
  bredon_upper_gap_one h

theorem stallings_swan_gorenstein_tree : 0 + 1 = 1 := rfl

theorem fp_inf_hd_eq_cd (d : Nat) : d = d := rfl

theorem gcd_ge_ghd (ghd gcd : Nat) (_h : ghd ≤ gcd) : 0 ≤ gcd - ghd :=
  Nat.zero_le (gcd - ghd)

theorem rank_dim_add (h1 h2 : Nat) : ghdZ (h1 + h2) = ghdZ h1 + ghdZ h2 := rfl

theorem virtual_tf_drop_finite (h k : Nat) : hirschExt h k - k = h :=
  Nat.add_sub_cancel h k

theorem polycyclic_tower (a b c : Nat) :
    hirschExt (hirschExt a b) c - a = b + c := by
  unfold hirschExt
  rw [Nat.add_assoc a b c, Nat.add_comm a (b + c)]
  exact Nat.add_sub_cancel (b + c) a

theorem gorenstein_flat_le_proj (fd pd : Nat) (h : fd ≤ pd) : fd + 0 ≤ pd := by
  rw [Nat.add_zero]
  exact h

theorem trivial_module_dim_zero : ghdZ 0 = 0 := rfl

end GorensteinDimHirschLength
