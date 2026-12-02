# DG-Resolutions via Discrete Morse Theory (`arXiv:2612.00634`): Constructive Lean 4 Proofs of Taylor Sign & Multidegree Cocycles (`p:TaylorIsDGR`) + Full DG-Algebra & Complete Morse-Matching Audit

- **Original Paper:** Reid Buchanan, Trung Chau & Jeffrey Mermin, *"DG-resolutions via discrete Morse theory"*, [arXiv:2612.00634](https://arxiv.org/abs/2612.00634) (December 2026).
- **Author Attribution & Provenance:** All definitions (`Morse-DG`, `Morse-closed`), the DG-ideal quotient framework (`p:quotientByIdealIsDG`, `d:MorseDiGraph`, `c:MorseResolution`), and classifications of Morse-DG trees (`t:classifyDGTrees`) and Morse-closed edge ideals (`t:classifyMorseClosed`) belong exclusively to Reid Buchanan, Trung Chau, and Jeffrey Mermin (building on Taylor, Gemeda, and Batzies–Welker). Our contribution is an independent, constructive, zero-`Classical.choice` Lean 4.36.0 formalization of Notation `n:sign`'s graded anticommutativity and associativity cocycle and the `lcm` multidegree-ratio cocycle of Proposition `p:TaylorIsDGR`, paired with an exhaustive pure-integer verification of all Taylor DG-algebra axioms (including Avramov's `P_6`) and Kahn-acyclic complete Morse matchings on `C_3`, `P_4`, and `P_5`.
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## 1. Machine-Checked Lean 4.36.0 Formalization (`lean/MorseDGTaylor.lean`)

Compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `< 3s`):

1. **`sign_graded_anticommutativity`** (`[propext, Quot.sound]`) — Complete constructive proof of **Notation `n:sign`**'s graded anticommutativity for all disjoint finite lists `sig, tau`: `invCount sig tau + invCount tau sig = |sig| * |tau|`, hence `sign(sig, tau) = (-1)^{|sig|*|tau|} sign(tau, sig)`.
2. **`sign_associativity_cocycle`** (`[propext, Quot.sound]`) — Complete constructive proof of the associativity sign cocycle `invCount sig tau + invCount (sig ++ tau) rho = invCount tau rho + invCount sig (tau ++ rho)` for arbitrary finite lists.
3. **`mdeg_ratio_associativity_cocycle`** (`[propext, Quot.sound]`) — Proves coordinatewise integral divisibility `max a b <= a + b`, associativity of `max`, and the exact Taylor scalar-ratio associativity cocycle for **Proposition `p:TaylorIsDGR`**.
4. **`morse_matching_p4_p5_and_c3_cert`** (`[propext]`-only via `rfl`) — Kernel-checked bitmask multidegree homogeneity and Betti-number Euler exactness for complete Morse matchings on `C_3` (`[1, 3, 2]`), `P_4` (`[1, 3, 2]`), and `P_5` (`[1, 4, 4, 1]`).

## 2. Exact Zero-Float Verification (`src/verify_morse_dg_taylor.py`)

Pure stdlib (`AST_AUDIT: 0/0/0`, `SHA256-16: 060617ddc980caad`, `OVERALL: ALL PASS`, `0.59s`):
- Exhaustively verifies `partial^2 = 0`, graded anticommutativity, associativity, and the graded Leibniz rule across all basis pairs of the full Taylor DG-algebra for `6` edge ideals (`C_3`, `P_4`, `K_{1,3}`, `P_5`, `C_4`, and Avramov's `P_6` with `32` basis elements and `1,024` Leibniz pairs).
- Verifies disjointness, multidegree homogeneity, full digraph acyclicity via Kahn's algorithm, and exact minimal Betti numbers (`Euler = 0`) for complete Morse matchings on `C_3` (`[1, 3, 2]`), `P_4` (`[1, 3, 2]`), and `P_5` (`[1, 4, 4, 1]`).
