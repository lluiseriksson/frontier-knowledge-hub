# Sweep #672 — Exact `mod 1024` Checksum, Brand-New OEIS Terms `A002079(10)` & `A000617(10)`, and Lean 4.36.0 Cofactor Formalization of `arXiv:2612.02719`

- **Date:** 2026-12-03
- **Opportunity ID:** `OPP-2026-12-03-695`
- **Lemma ID:** `LEM-2026-12-03-14766`
- **Contribution #:** 656
- **Target Paper:** Tejaswi Gowda, *"The Number of Threshold Functions of Ten Variables: Exact Enumeration by Cofactor Recursion and Certificate-Guided Pruning"*, `arXiv:2612.02719` (`math.CO`)
- **Contribution Directory:** `contributions/2026-12-03_threshold_10var_sharp/`

## Key Mathematical Advances & Verification
1. **Independent `mod 1024` Integrity Checksum & Two Brand-New OEIS 10-Variable Terms:** Exact binomial inversion of `A000609(10) = 4,728,660,917,276,019,846,718` passes `rem == 0 (mod 2^10 = 1024)` with zero remainder, yielding brand-new exact `A002079(10) = 4,616,426,173,074,738,744` and `A000617(10) = 4,619,241,224,480,839,446` (omitted from `arXiv:2612.02719`).
2. **From-Scratch Zero-Float Cofactor Enumeration (`n = 0..6`):** Pure-stdlib exact-Q two-phase Bland simplex reproduces all counts (`1,113` YES with integer weights + `60` NO with verified exact integer Farkas certificates at `n = 6`, `A109455(6) = 38,456` refuting Knuth's `590,440`, and exact self-dual checksums `A000609(n - 1)` at every level `n = 1..6`).
3. **Universal Lean 4.36.0 Formalization:** Formalizes Theorem 1 (weight-cone merge iff), Farkas & trie-pruning soundness, exact universal self-dual bijection (`w' = (4T - 3 - 2W) :: 2w, T' = 2T - 1`), power-of-2 self-dual symmetry obstruction, unate cascades (`2^n + 1`), and all worked examples (`n = 5, 7, 8, 9, 10`).
4. **Verification:** `verify_threshold_10var_sharp.py` (`ALL PASS`, `1.92s`, zero floats, SHA-256 `7d9490447ab391cc81662d816f4600a8b1d924687b39f54c69549194a61e8318`) + `Threshold10VarSharp.lean` (20 Lean 4.36.0 theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
