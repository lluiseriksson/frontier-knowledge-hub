# Cycle #529: Hyperfiniteness of Cohen Generic Equivalence via Asymptotic Separation (`arXiv:2611.30679`)

- **Paper:** Iian B. Smythe (University of Winnipeg), *Equivalence of Cohen generics is hyperfinite* ([arXiv:2611.30679](https://arxiv.org/abs/2611.30679), `math.LO`; digesting GPT-6 Astra proof prompted by Z. Vidnyánszky)
- **Source Audited:** `papers/2611_30679/main.tex` (`239` lines, full read)

## Key Mathematical Contributions
1. **`Theorem \ref{thm:general_hf}` & `Theorem \ref{thm:cohen_is_hf}`:** Proves any countable group `\Gamma = \{f_n : n \in \omega\}` of meager-class preserving Borel bijections coded in a countable transitive model `M` induces a **hyperfinite** orbit equivalence relation on the space `\mathcal{C}_M` of `M`-generic Cohen reals. By Vop\v{e}nka–H\'{a}jek and Maharam–Stone (`Lemma \ref{lem:realize}`), `\equiv^{\mathbb{C}}_M` (`M[x] = M[y]`) is hyperfinite, resolving Question 2 of Smythe (2022) and eliminating it as a union-problem counterexample.
2. **Asymptotic Separation Index & Index-`2` Subequivalence Construction:** Recursively builds finite Borel equivalence relations `F_n \subseteq R_n` (`F_0 = \Delta_{2^\omega}`) using selectors `s_{n-1}`, locally finite graphs `H_n` whose edges join `(f_i)_{i<n}` and `F_{n-1}`-cliques, Conley–Jackson–Marks–Seward–Tucker-Drob's generic `asi(H_n \upharpoonright D_n) \le 1` decomposition (`D_n = A_n^0 \sqcup A_n^1`), 4-hop triangle inequality (`\rho_{H_n}(s_{n-1}(u), s_{n-1}(v)) \le 4`), and binary pigeonhole showing `F = \bigcup_n F_n \upharpoonright \mathcal{C}_M` has index `<= 2` in `E`.

## Full TeX Source Audit (`main.tex`, `239` lines)
- **Line 188 (`F_n`-class vs `F_{n-1}`-class typo):** States `"in which each F_n-class is a clique"`, whereas `H_n` (`line 186`) is defined from `F_{n-1}` BEFORE `F_n` is constructed on `line 194`! Must read `F_{n-1}`-class.
- **Line 190 (`D` missing subscript):** Writes `D = A_n^0 \sqcup A_n^1` right after introducing `D_n` (instead of `D_n = A_n^0 \sqcup A_n^1`).
- **Lines 207 vs 212 (`T_n` vs `T_n(x)`):** Defines `T_n` without `x` on `line 207`, then writes `T_n(x)` on lines 212 and 229.
- **Lines 60, 107, 119 (typos):** `"It it is"` (`line 60`), `"algbera"` (`line 107`), `"there g"` missing `"is"` (`line 119`).

## Verification Artifacts
- `verify_cohen_generics_hyperfinite.py`: Pure-stdlib zero-float verifier (`python -W error`) running concrete multi-stage finite orbit graphs `H_n` on generating permutations `(f_0, ..., f_3)`, checking `F_{n-1}`-clique connectivity (correcting `line 188`), selector construction `s_{n-1}`, two-color `asi <= 1` `H_n^{\le 4}` decomposition `P_n`, pullback inclusion `F_{n-1} \subseteq F_n \subseteq R_n`, 4-step triangle inequality on `T_n(x)`, Claim 1 & Claim 2 (`index <= 2`), plus Cantor-cube `MCP` group closure.
- `CohenGenericsHyperfinite.lean`: `20` constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
