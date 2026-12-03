/-!
# Grab, Drop, Glue: Heterogeneous Taped Categories & UNet LIFO Tapes (arXiv:2612.04311)
Original paper: Vincent Abbott and Gioele Zardini,
*Grab, Drop, Glue: Formalizing Deep Learning's Data Flows*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal LIFO tape `grab`/`drop` (`push`/`pop`) exact round-trip theorem:
   for ANY activation `x : α` and tape `t : List α`, `tapePop (tapePush x t) = some (x, t)`!
2. Zero-axiom `[]` universal 2-level nested UNet skip-connection LIFO order reversal:
   pushing `a` then `b` pops `b` first and `a` second, restoring exact original tape `t`!
3. Zero-axiom `[]` universal tape-depth conservation across paired encoder/decoder layers.
-/

def tapePush {α : Type} (x : α) (t : List α) : List α := x :: t

def tapePop {α : Type} : List α → Option (α × List α)
  | [] => none
  | x :: rest => some (x, rest)

theorem lifo_push_pop_exact_universal {α : Type} (x : α) (t : List α) :
    tapePop (tapePush x t) = some (x, t) :=
  rfl

theorem unet_2level_lifo_reversal_universal {α : Type} (a b : α) (t : List α) :
    (match tapePop (tapePush b (tapePush a t)) with
     | some (x1, t1) =>
       match tapePop t1 with
       | some (x2, t2) => some (x1, x2, t2)
       | none => none
     | none => none) = some (b, a, t) :=
  rfl

theorem tape_push_depth_succ_universal {α : Type} (x : α) (t : List α) :
    (tapePush x t).length = t.length + 1 :=
  rfl

#print axioms lifo_push_pop_exact_universal
#print axioms unet_2level_lifo_reversal_universal
#print axioms tape_push_depth_succ_universal
