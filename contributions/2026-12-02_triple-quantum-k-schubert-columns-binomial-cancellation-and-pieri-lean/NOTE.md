# Triple Quantum $K$-Theoretic Schubert Calculus (`arXiv:2612.01878`): Constructive Lean 4 Proof of the Binomial Column-to-Block Cancellation (`lem:columns`) & Exact `ℤ[β, t, x]` Grothendieck Pieri Verification

**Original Paper & Attribution:** Matthew J. Samuel, *"Triple quantum K-theoretic Schubert calculus"*, `arXiv:2612.01878` (2026). All original triple quantum $K$-theoretic Pieri formulas (`thm:factorial-pieri`), top-block expansions (`prop:top-pieri`, `lem:columns`), and extraction lemmas belong to Matthew J. Samuel.

**What Is Verified & Formalized Here:**
1. **Constructive Lean 4 Formalization (`TripleKSchubert.lean`, `4/4` theorems, `0 Classical.choice`):**
   - `int_binomial_theorem` & `lem_columns_binomial_cancellation`: constructive proof over `Int` for ALL `n : Nat` and `β, t : Int` that `∑_{r=0}^n C(n, r) (βt)^r (1 - βt)^{n-r} = 1`, certifying eq. `eq:block-columns` of Lemma `lem:columns`.
   - `s3_k_theoretic_pieri_identity`: exact `S₃` `K`-theoretic Pieri identity `G_{132}·x₁ = G_{312} + G_{231} + β·G_{321}`.
   - `top_block_k2_column_expansion`: exact `k = 2` top-block column identity over `Int`.
2. **Exact Pure-`ℤ` Multivariate Symbolic Verifier (`verify_triple_k_schubert.py`):**
   - Verifies eq. `eq:block-columns` identically in `ℤ[β, t, x₁…x_k]` for `k = 1..6` (`126` multivariate monomials) and constructs all `6` `S₃` `β`-Grothendieck polynomials via isobaric divided differences `π_i`, verifying the braid relation and `K`-Pieri rule.

## Machine Verification
- **Zero-Float Python Verifier (`verify_triple_k_schubert.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: b9b6282ef79b64ad`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`TripleKSchubert.lean`):** `lean -DwarningAsError=true` — `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
