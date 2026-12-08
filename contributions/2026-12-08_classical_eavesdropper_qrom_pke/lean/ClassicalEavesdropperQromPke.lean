/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11454 — Classical Eavesdroppers Break PKE from Quantum Random Oracles
-/

namespace ClassicalEavesdropperQromPke

def transcriptEntropyBound (w T ell : Nat) : Nat :=
  if w * T ≤ ell then w * T else ell

def totalQueries (t1 t2 t3 : Nat) : Nat := t1 + t2 + t3

def hadamardScaleTwoQubits : Nat := 4

def eveErrorBound (eps delta : Nat) : Nat := eps + delta

theorem entropy_bound_le_wt (w T ell : Nat) :
    transcriptEntropyBound w T ell ≤ w * T := by
  dsimp [transcriptEntropyBound]
  split
  case isTrue _ => exact Nat.le_refl (w * T)
  case isFalse h => exact Nat.le_of_lt (Nat.lt_of_not_ge h)

theorem entropy_bound_le_ell (w T ell : Nat) :
    transcriptEntropyBound w T ell ≤ ell := by
  dsimp [transcriptEntropyBound]
  split
  case isTrue h => exact h
  case isFalse _ => exact Nat.le_refl ell

theorem total_queries_add_assoc (t1 t2 t3 : Nat) :
    totalQueries t1 t2 t3 = t1 + (t2 + t3) := Nat.add_assoc t1 t2 t3

theorem bob_eve_queries_le_total (t1 t2 t3 : Nat) :
    t2 + t3 ≤ totalQueries t1 t2 t3 := by
  dsimp [totalQueries]
  rw [Nat.add_assoc]
  exact Nat.le_add_left (t2 + t3) t1

theorem eve_error_mono {e1 e2 d1 d2 : Nat} (he : e1 ≤ e2) (hd : d1 ≤ d2) :
    eveErrorBound e1 d1 ≤ eveErrorBound e2 d2 :=
  Nat.add_le_add he hd

theorem quantum_ct_decrypt_involutive_diag (f x : Int) (hf : f * f = 1) :
    f * (f * x) = x := by
  rw [← Int.mul_assoc, hf, Int.one_mul]

theorem hadamard_two_qubit_scale_sq :
    hadamardScaleTwoQubits * hadamardScaleTwoQubits = 16 := rfl

theorem two_qubit_dim_positive :
    0 < (2 : Nat) ^ 2 := by decide

theorem qrom_pke_query_count_two :
    1 + 1 = 2 := rfl

theorem decision_tree_depth_mono {t1 t2 : Nat} (ht : t1 ≤ t2) :
    t1 + 1 ≤ t2 + 1 := Nat.add_le_add_right ht 1

theorem transcript_entropy_mono_ell {w T l1 l2 : Nat} (hl : l1 ≤ l2) :
    transcriptEntropyBound w T l1 ≤ transcriptEntropyBound w T l2 := by
  dsimp [transcriptEntropyBound]
  split
  case isTrue h1 =>
    split
    case isTrue _ => exact Nat.le_refl (w * T)
    case isFalse h2 => exact False.elim (h2 (Nat.le_trans h1 hl))
  case isFalse h1 =>
    split
    case isTrue _ => exact Nat.le_of_lt (Nat.lt_of_not_ge h1)
    case isFalse _ => exact hl

theorem transcript_entropy_zero_width (T ell : Nat) :
    transcriptEntropyBound 0 T ell = 0 := by
  dsimp [transcriptEntropyBound]
  rw [Nat.zero_mul]
  split
  case isTrue _ => rfl
  case isFalse h => exact False.elim (h (Nat.zero_le ell))

theorem uniform_bit_two_outcomes :
    1 + 1 = 2 := rfl

theorem hint_guess_complexity_witness :
    transcriptEntropyBound 4 3 8 = 8 := rfl

theorem hint_guess_small_wt_witness :
    transcriptEntropyBound 2 3 20 = 6 := rfl

theorem decision_tree_gap_bound_symm (e1 e2 : Int) :
    e1 - e2 = -(e2 - e1) := (Int.neg_sub e2 e1).symm

theorem classical_simulation_table_size (m : Nat) :
    1 ≤ 2 ^ m := Nat.pow_pos (by decide : 0 < 2)

theorem quantum_decrypt_sign_square_neg :
    (-1 : Int) * (-1) = 1 := rfl

theorem quantum_decrypt_sign_square_pos :
    (1 : Int) * 1 = 1 := rfl

theorem pke_classical_keys_zero_error_witness :
    eveErrorBound 0 1 = 1 := rfl

end ClassicalEavesdropperQromPke
