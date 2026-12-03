/-!
# J2KMigBench: Complete vs Partial Java-to-Kotlin Migration Criterion (arXiv:2612.00798)
Original paper: Moshood A. Fakorede, Marcoantoni Rubio-Gonzalez, and Umar Farooq,
*J2KMigBench: Evaluating LLMs on Java-to-Kotlin Migration in Real-World Repositories*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal migration-incompleteness refutation theorem:
   defining `FullResolved p := Compiles p ∧ TestsPass p ∧ ∀ f, Req f → Converted p f`,
   a single unmigrated target file `f0` refutes `FullResolved p` EVEN WHEN `Compiles p ∧ TestsPass p`!
2. Zero-axiom `[]` universal refutation of `(Compiles ∧ TestsPass → FullResolved)` from a single
   compiling partial-migration patch!
3. Zero-axiom `[]` exact rational benchmark bracket `(25/31 ∈ (0.806, 0.807), 26/31 ∈ (0.838, 0.839))`.
-/

def FullResolved {Patch File : Type}
    (Compiles TestsPass : Patch → Prop) (Req : File → Prop) (Conv : Patch → File → Prop)
    (p : Patch) : Prop :=
  Compiles p ∧ TestsPass p ∧ ∀ f, Req f → Conv p f

theorem missing_target_refutes_resolution_universal {Patch File : Type}
    (Compiles TestsPass : Patch → Prop) (Req : File → Prop) (Conv : Patch → File → Prop)
    (p : Patch) (f0 : File) (hreq : Req f0) (hnot : ¬ Conv p f0) :
    ¬ FullResolved Compiles TestsPass Req Conv p :=
  fun hres => hnot (hres.2.2 f0 hreq)

theorem build_tests_insufficient_for_migration_universal {Patch : Type}
    (Compiles TestsPass FullRes : Patch → Prop)
    (p0 : Patch) (hc : Compiles p0) (ht : TestsPass p0) (hnf : ¬ FullRes p0) :
    ¬ (∀ p, Compiles p → TestsPass p → FullRes p) :=
  fun hall => hnf (hall p0 hc ht)

theorem j2kmig_complete_kernel :
    ((806 * 31 : Nat) < 25 * 1000) ∧ ((25 * 1000 : Nat) < 807 * 31) ∧
    ((838 * 31 : Nat) < 26 * 1000) ∧ ((26 * 1000 : Nat) < 839 * 31) :=
  ⟨by decide, by decide, by decide, by decide⟩

#print axioms missing_target_refutes_resolution_universal
#print axioms build_tests_insufficient_for_migration_universal
#print axioms j2kmig_complete_kernel
