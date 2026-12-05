# Cycle #508 — Semantics-Preserving Compilers via Operadic & Factorization Algebras (`arXiv:2611.36994`)

- **Paper:** *Semantics-Preserving Compilers via Operadic Algebras and Factorization Algebras* (`arXiv:2611.36994`)
- **Author:** Yuwen Gu (Shanghai Center for Mathematical Sciences, Fudan University)
- **Target Theorems, Algebras & Verified Algorithms Checked:**
  1. **Pointed Strict-Totalization Semantic Algebras (`prop:semantic-algebra`, `prop:semantic-restriction-and-embedding`):**
     - Adjunction of $\ast$ (`Option`) with strict propagation preserves operadic composition `(f_A o (g_1,...,g_k))^* = f^* o (g_1^*,...,g_k^*)` (`eq:strict-totalization-substitution`).
     - Non-associativity witness under bounded signed overflow (`sec:semantic-algebra`, lines 630–634): $(M + 1) + (-1) = \ast \neq M = M + (1 + (-1))$.
     - Canonical section/retraction $\operatorname{res} \circ \iota = \mathrm{id}_{A_{\mathcal{L}}}$ and semantic restriction $q \circ \iota = \mathrm{id}_{j_! A_X}$ (`prop:program-semantic-restriction`, `thm:faithful-compiler-construction`, `prop:compiled-program-semantic-equivalence`).
  2. **Program Fragment Factorization Algebra (`prop:program-prefactorization`, `prop:program-factorization`):**
     Subalgebras $\mathcal{F}_X(U) = j_{U!} A_U = \langle S_U \rangle_X \hookrightarrow A_X$ form a factorization algebra satisfying $\mathcal{F}_X(U_1 \sqcup U_2) = \mathcal{F}_X(U_1) \vee \mathcal{F}_X(U_2)$ and global reconstruction $A_X = \bigvee_f \mathcal{F}_X(U_f)$.
  3. **ML-KEM Polynomial Multiplication in $\mathbb{F}_{3329}[X]/(X^{256}+1)$ (`subsec:application-mlkem`):**
     - Word-product bound $3328^2 = 11{,}075{,}584 < 2^{32}$, monomial wrap $X^{255} \cdot X \equiv 3328 \pmod{3329}$, and quadratic layer $(a_0 + a_1 X)(b_0 + b_1 X) \equiv (a_0 b_0 + \gamma a_1 b_1) + (a_0 b_1 + a_1 b_0) X \pmod{X^2 - \gamma}$.
  4. **Mod-2 Milnor Multiplication & Slot-73 Boundary Check (`subsec:application-milnor`):**
     - Exact admissible Milnor matrix enumeration dual to $\Delta(\xi_k) = \sum_{i=0}^k \xi_{k-i}^{2^i} \otimes \xi_i$, independently reproducing $\mathrm{Sq}(2e_1 + e_8)\,\mathrm{Sq}(e_1) = \mathrm{Sq}(e_2 + e_8) + \mathrm{Sq}(3e_1 + e_8)$ (degree $258$) and verifying all initialized slots $i + j \le 8$ inside the $9 \times 9$ grid vs uninitialized slot $9\cdot 8 + 1 = 73$.

## Source Typos Identified
- `03-compiler.tex` line 6: `consturction` -> `construction`, `transalte` -> `translate`.
- `05-local-to-global-reconstruction.tex` line 5: `complier`, `informtaion`; line 12: `pragment`.

## Verification Artifacts
- Pure-stdlib operadic strict-totalization, extension-by-zero, ML-KEM $\mathbb{F}_{3329}$, and Milnor matrix verifier: [verify_operadic_compiler_factorization.py](verify_operadic_compiler_factorization.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [OperadicCompilerFactorization.lean](OperadicCompilerFactorization.lean)
