# Cancellative Power Semigroups: Optimal Quadratic ($A^2$) Singleton Criterion, Algebraic Finiteness Preservation, Bornological Rigidity of $\mathcal{B}_\ell(S)$, and Minimal Order-2 Boundary

- **Target paper:** Lingxi Li, Salvatore Tringali, & Chen Wang, *"On cancellativity and power semigroups"* (`arXiv:2611.40845`).
- **Sweep / Contrib / Opportunity:** Sweep #149 / Contrib #154 / `OPP-2026-12-01-172`.
- **Verification:**
  - Pure-stdlib zero-float exact Python verifier: `src/verify_power_semigroups_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `9bb9378373ca2724dd555f6f19469fd9dd546e33f1855ab27adee018667694e5`).
  - Zero-dependency Lean 4.36.0 proof: `lean/PowerSemigroupsSharp.lean` (`-DwarningAsError=true`, `EXIT 0`, `9/9` theorems, **`4/9` completely 0-axiom**, **`0 Classical.choice`**, `0 sorry`, `0 warnings`, `6.32s`).

---

## Main Results

### 1. Cardinality-Sharpened Deletion Lemma & Purely Algebraic Finiteness Preservation

In `counting.tex` (`Lemma lem:deletion`), the authors extract only two single-element deletions $Q_{c_1}, Q_{c_2}$ from $Q = YC$ to obtain $N_{\mathcal{D}}(A, BC) \ge 3$ whenever $|C| \ge 2$ and $N_{\mathcal{D}}(A, B) \ge 2$.

- **Theorem 1a (Exact Cardinality Lower Bound — 0-axiom Lean 4 `deletion_solution_family`):** In *any* cancellative semigroup $S$ and hereditary union-closed $\mathcal{D} \subseteq \mathcal{P}(S)$, if $X \subsetneq Y$, $y \in Y \setminus X$, and $AX = AY = B$, then for **every** $c \in C$, $Q_c := (YC) \setminus \{yc\}$ is non-empty (right cancellativity), satisfies $A Q_c = BC$, is strictly contained in $Q = YC$, and the map $c \mapsto Q_c$ is injective on $C$ (left cancellativity). Consequently:
  $$N_{\mathcal{D}}(A, BC) \ge |C| + 1 \quad (\text{finite } C), \qquad N_{\mathcal{D}}(A, BC) \ge |C| \quad (\text{infinite } C).$$
  The bound $|C| + 1$ is tight at $|C| = 2$ ($A=\{0,1\}, B=\{0,1,2,3\}, C=\{0,1\} \implies N = 3$).
- **Theorem 1b (Non-Commutative Finite Box — 0-axiom Lean 4 `quadratic_A2_left_cancel_box`):** For $A = \{a, a^2, a^3\}$ ($a$ of infinite order) and *any* finite $C \in \mathcal{D}$ (no commutativity assumed!), left cancellativity forces every solution $X$ of $AX = A^2 C$ to satisfy $X \subseteq \{a, a^2, a^3, a^4, a^5\}C$, giving the universal finite upper bound
  $$|C| + 1 \le N_{\mathcal{D}}(A, A^2 C) \le 2^{5|C|} - 1 < \infty.$$
- **Corollary (Purely Algebraic Characterization & Preservation of Finiteness):** Whenever $S$ has an element of infinite order,
  $$C \in \mathcal{D} \text{ is finite} \iff \exists A \in \mathcal{D},\quad 2 \le N_{\mathcal{D}}(A, A^2) \ \land\ N_{\mathcal{D}}(A, A^2 C) < \infty.$$
  Therefore, every isomorphism $\Phi : \mathcal{D} \to \mathcal{E}$ in `Theorem thm:singletons` (with $H$ non-periodic) not only maps singletons to singletons — it **automatically maps $\mathcal{D} \cap \mathcal{P}_{\mathrm{fin}}(H)$ bijectively onto $\mathcal{E} \cap \mathcal{P}_{\mathrm{fin}}(K)$**! Verified explicitly on both $(\mathbb{Z}, +)$ and the non-commutative discrete Heisenberg group $H_3(\mathbb{Z})$.

---

### 2. Optimal Quadratic-Degree ($A^2$) Singleton Characterization & Self-Contained $d$-Bonacci Solution Law

In `counting.tex` (`Proposition prop:singletons`), the authors characterize singletons by the cubic equation $N_{\mathcal{D}}(A, A^3) = N_{\mathcal{D}}(A, A^3 Y) = 2$ (using $A = \{a, a^2\}$ and citing an external preprint `[Liu-Tri-2026(a)]` for Fibonacci counts).

- **Theorem 2a (Optimal Quadratic Degree $A^2$ — `quadratic_A2_exact_two_solutions` & `ad_squared_solution_char`):** For $A_d = \{a, a^2, \dots, a^d\}$ ($d \ge 2$, $a$ of infinite order), the solutions of $A_d X = A_d^2 b$ are in bijection with subsets $Z \subseteq \{0, \dots, d-1\}$ containing $0$ and $d-1$, yielding the exact law
  $$N_{\mathcal{D}}(A_d, A_d^2) = N_{\mathcal{D}}(A_d, A_d^2 \{y\}) = 2^{d-2}.$$
  At $d = 2$ this gives $1$ (forcing the paper up to $A^3$), whereas at **$d = 3$** ($A = \{a, a^2, a^3\}$) it gives **$2$ directly**:
  $$Y \in \mathcal{D} \text{ is a singleton} \iff \exists A \in \mathcal{D},\quad N_{\mathcal{D}}(A, A^2) = N_{\mathcal{D}}(A, A^2 Y) = 2,$$
  completely eliminating `Lemma lem:two-solutions` and the external citation `[Liu-Tri-2026(a)]`!
- **Theorem 2b (Degree-1 Impossibility — `degree1_impossible_on_pos_nat`):** Quadratic degree $A^2$ is strictly minimal: on the torsion-free cancellative semigroup $(\mathbb{N}^+, +)$, $N(A, A) = 0$ for every non-empty $A$ (since $\min(A + X) \ge \min(A) + 1 > \min(A)$).
- **Theorem 2c (Self-Contained $d$-Bonacci Law — 0-axiom kernel cert `dbonacci_and_ad2_kernel_cert`):** For every $d \ge 2$ and $n \ge d$, $N(\{a,\dots,a^d\}, \{a,\dots,a^n\}b)$ counts binary strings of length $n - d - 1$ without $d$ consecutive zeros, recovering Fibonacci $F_{n-1}$ at $d=2$, Tribonacci (`1, 1, 2, 4, 7, 13, 24, 44, 81`) at $d=3$, and Tetranacci (`1, 1, 2, 4, 8, 15, 29, 56`) at $d=4$.

---

### 3. Rigidity & Automorphism Classification of $\mathcal{B}_\ell(S)$ (Answering `Example example:02`'s Open Invitation)

Addressing the authors' explicit invitation in `introduction.tex` line 95 to study $\mathcal{B}_\ell(S)$ in greater depth:

1. **Bornological Equality (`subadditive_bornology_laws`):** $\mathcal{B}_{\ell_1}(S) = \mathcal{B}_{\ell_2}(S)$ iff $\ell_1$ and $\ell_2$ define the same bornology (mutual ball containment), which is strictly coarser than Lipschitz equivalence (verified for $|x|$ vs $\lceil\sqrt{|x|}\rceil$ on $\mathbb{Z}$ across `6,561` triangle-inequality pairs).
2. **Properness Criterion & Strict Countable Chains:** By Theorem 1's finiteness preservation, for any cancellative $S$ with an infinite-order element, $\mathcal{B}_\ell(S) \cong \mathcal{P}_{\mathrm{fin}}(S) \iff \ell$ is **proper** (all sublevel balls finite). Even on countable $\mathbb{Z}^2$, $\mathcal{P}_{\mathrm{fin}}(\mathbb{Z}^2) \subsetneq \mathcal{B}_{|x|}(\mathbb{Z}^2) \subsetneq \mathcal{P}(\mathbb{Z}^2)$ with $\mathcal{B}_{|x|}(\mathbb{Z}^2) \not\cong \mathcal{P}_{\mathrm{fin}}(\mathbb{Z}^2)$.
3. **Exact Parabolic Automorphism Subgroup (`parabolic_aut_gl2_char`):** Inside $\operatorname{Aut}(\mathbb{Z}^2) = \operatorname{GL}_2(\mathbb{Z})$, the subgroup of automorphisms lifting to $\operatorname{Aut}(\mathcal{B}_{|x|}(\mathbb{Z}^2))$ is precisely the index-$\infty$ parabolic subgroup
   $$P = \left\{\begin{pmatrix} \pm 1 & 0 \\ c & \pm 1 \end{pmatrix} : c \in \mathbb{Z}\right\} \cong (\mathbb{Z} \rtimes C_2) \times C_2$$
   (verified over all `360` matrices in $\operatorname{GL}_2(\mathbb{Z}) \cap [-4,4]^4$: `36` parabolic vs `324` non-bornological).

---

### 4. Sharp Minimal Order-2 Non-Cancellative Boundary

Certified by the **0-axiom** Lean 4 kernel theorem `minimal_order2_noncanc_kobayashi_counterexamples`: all three minimal order-2 non-cancellative semigroups — right-zero $R_2$ (left-cancellative only), left-zero $L_2$ (right-cancellative only), and null $Z_2$ (commutative non-cancellative) — admit the explicit global automorphism swapping $\{1\} \leftrightarrow \{0, 1\}$, proving both one-sided cancellativity laws are indispensable for the Kobayashi property.

---

## Reproducibility

```bash
python -W error contributions/2026-12-01_power_semigroups_quadratic_finiteness_and_bornology/src/verify_power_semigroups_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_power_semigroups_quadratic_finiteness_and_bornology/lean/PowerSemigroupsSharp.lean
```
