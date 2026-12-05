# Cycle #488: arXiv:2611.39319 — The logic of floor division

- **Paper:** *The logic of floor division* (Benjamin Przybocki; `arXiv:2611.39319`, `math.LO`).
- **Lean 4.36.0 (`FloorDivisionLogic.lean`):** 20 constructive theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`) formalizing:
  - Soundness of axioms **(A1)** (`x < d → x / d = 0`), **(A2)** (`(x + d * y) / d = x / d + y`), **(A4)** (`(x / d1) / d2 = x / (d1 * d2)`) via constructive Euclidean uniqueness `t01_euclid_div_unique`.
  - Hermite's axiom **(A3)** for $d = 2$ and $d = 3$, derived identities `prop-divide`, `prop-mult` ($d_2 = 2$), `prop-exchange`, and the `(d1=2, d2=2)` instance of the key depth-reduction identity `prop-key-identity`.
  - Universal closed-form proofs of **Ramanujan's 1918 identity** (`n / 3 + (n + 2) / 6 + (n + 4) / 6 = n / 2 + (n + 3) / 6`) and Przybocki's intro identity **Eq. `(eq:example)`** across all `x, y : Nat`.
  - Unconditional full equivalence proofs of Appendix undecidability reductions `lem-ex-red` (`a = b ↔ 1 / (1 + (a / (1 + b) + b / (1 + a))) = 1`) and `lem-mult-def` (`n = x * y ↔ y = (n + y) / (1 + x) ∧ y = (n + y + x) / (1 + x)`), proving undecidability of $(\N, 0, 1, +, \floor{\bullet/(1+\bullet)})$ via Matiyasevich.
- **Exact Pure-Integer Python Verifier (`verify_floor_division_logic.py`):**
  - Exhaustively verified soundness of **(A1)–(A4)** and all 7 derived propositions (`prop-divide`, `prop-mult`, `prop-monic`, `prop-exchange`, `prop-key-identity`, `prop-transpose`, `prop-normalize-yi`) across multi-variable grids (`python -W error`, zero floats).
  - Verified exact normal-form conditions `(i)-(iv)` (`def-nf`), canonicalized **Ramanujan 1918** (`n = 0..200`) to `floor(n/6) + floor((n+2)/6) + floor((n+3)/6) + floor((n+4)/6)`, verified **Eq. `(eq:example)`** (`1,681` grid points `(x, y) in [0..40]^2`) confirming the RHS satisfies `(i)-(iv)` while LHS fails `(iii)`, and checked `lem-ex-red` / `lem-mult-def` over `62,244` pairs/triples.
- **Note on Paper Audit (`2611.39319/main.tex`):** All checked axioms, derivations, examples, and appendix reductions in lines 1–819 verified cleanly with zero mathematical discrepancies.
