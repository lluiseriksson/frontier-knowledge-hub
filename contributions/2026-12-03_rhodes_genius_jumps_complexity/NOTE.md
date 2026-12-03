# Complete Verification & Lean 4 Formalization of Nehaniv's Rhodes "Genius Jump" Monoids (`arXiv:2612.02521`)

- **Target Paper:** Chrystopher L. Nehaniv, *Maximal Subsemigroups of Complexity $n$ in Transformation Monoids of Complexity $2n+1$*, `arXiv:2612.02521` (`math.GR`, 30 Nov 2026).
- **Headline Result Verified & Extended:** Nehaniv resolves John Rhodes' 1970/2010 sharpness assertion (`Theorem 3.29a(2)`): for every $n \ge 1$, there exists a finite transformation monoid $(X_n, S_n)$ on $|X_n| = 2(n+2)3^{n+1} + 1$ points with a single regular $\mathscr{J}$-class $J_n$ such that $M_n = S_n \setminus J_n$ is a maximal proper subsemigroup with $\operatorname{cpx}(S_n) = 2n + 1$ and $\operatorname{cpx}(M_n) = n$.

---

## 1. New Exact Structural Corollaries Established & Formalized

1. **Exact Closed-Form Cardinality Laws (`monoid_cardinality_closed_forms`):**
   - Upper row monoid $T_n$: $|T_1| = 2$, $|T_{i+1}| = 3 + 9 |T_i| \implies$
     $$|T_n| = \frac{19 \cdot 9^{n-1} - 3}{8} \qquad (2,\; 21,\; 192,\; 1731,\; \dots).$$
   - Rank-5 row ideal $K_n = Q_n \setminus T_n$: $|K_n| = (2 \cdot 3^{n-1})^2 \cdot 3 = 4 \cdot 3^{2n-1}$ (`12, 108, 972, ...`).
   - Middle $\mathscr{J}$-class $J_n \cong \mathcal{M}(\mathbb{Z}_9; I_n, \Lambda_n, \mathbb{P}_n)$: $|J_n| = 4 \cdot 9^n$ (`36, 324, 2916, ...`).
2. **Idempotent Generation of the Middle $\mathscr{J}$-Class (`rees_matrix_seed_idempotent_generated`):**
   - In Nehaniv's Rees matrix representation of $J_n$ over $\mathbb{Z}_9$, the top-left $2 \times 2$ block of $\mathbb{P}_n$ is always $\mathbb{P}_1 = \begin{pmatrix} 1 & \xi \\ \xi & 1 \end{pmatrix}$ (additive mod $9$: $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$). Hence $e_{0,0} e_{1,1} e_{0,0} = (0, 2, 0)$ generates $\mathbb{Z}_9$ since $2 \cdot 5 \equiv 1 \pmod 9$, proving that **$\langle E(J_n) \rangle = J_n$ for every $n \ge 1$** — the entire deleted $\mathscr{J}$-class driving the complexity jump $n \mapsto 2n + 1$ is purely idempotent-generated!

---

## 2. Independent Zero-Float Exact Verification & Lean 4.36.0 Formalization

- **Pure-stdlib zero-float verifier (no GAP needed):** [`src/verify_rhodes_genius_jumps_complexity.py`](src/verify_rhodes_genius_jumps_complexity.py) (`python -W error`, `ELAPSED_MS = 320`, `OVERALL: ALL PASS`)
  - **Row monoids $T_n, K_n, Q_n$ ($n = 1, 2, 3$):** Exact full enumeration verifying $|T_n| = [2, 21, 192]$, $|K_n| = [12, 108, 972]$, exact ranks $\{9 \cdot 3^j\}$, exhaustive Row Undo Identities (`Lemma 3.2`) on 100% of $T_1, T_2, T_3$, and exhaustive Fibre Separation (`Lemma 3.3`) across `396` fibre/image pairs for $n = 2$.
  - **Coupled monoids $(X_n, S_n)$ ($|X_n| = [55, 217, 811]$ for $n = 1, 2, 3$):**
    - Verified strictly descending $(2n+1)$-level idempotent chain $e_1 > \cdots > e_{2n+1}$, all upper essential dependencies $p q p = \lambda_i(a_i)$, middle order-9 group $g = E E' E$ ($g^3 \ne E, g^9 = E, h_n^2 = g$), critical interface $F L_1 L_2 L_0 F = \overline{(0\ 1)}$, and all lower collapse transpositions.
    - Verified exact Rees matrix isomorphism and idempotent generation $\langle E(J_n) \rangle = J_n$ for $|J_1| = 36, |J_2| = 324, |J_3| = 2,916$.
    - Verified **100% regeneration / maximality (`Lemma 6.1` & `Prop. 6.2`)** on EVERY element of $J_1$ (`36/36`) and $J_2$ (`324/324`) via explicit $(\widehat{u} j \widehat{v})^m = E$, plus full enumeration & parallelization audit of $M_1 \prec P_1 \times V_1$.
  - **Deterministic SHA-256 certificate:** `4b6bda0aee5202fbbe35f304552397a782dcf87fd366c8d091b6ba3d93a80af3` ([`certificates/rhodes_genius_jumps_complexity_cert.json`](certificates/rhodes_genius_jumps_complexity_cert.json)).
- **Zero-dependency Lean 4.36.0 proof:** [`lean/RhodesGeniusJumpsComplexity.lean`](lean/RhodesGeniusJumpsComplexity.lean) (`20/20` theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
