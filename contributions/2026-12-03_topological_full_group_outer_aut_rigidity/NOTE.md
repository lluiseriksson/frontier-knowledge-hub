# Base-Parity Obstruction for $\operatorname{Out}(\mathcal{K}_m)$, Exact CRT 2-Valuation Isotropy Law, and Constructive Outer-Automorphism Rigidity in Bruce–Takeishi (`arXiv:2612.03189`)

- **Target Paper:** Chris Bruce & Takuya Takeishi, *Every countable group is the outer automorphism group of a topological full group*, `arXiv:2612.03189` (`math.GR`, December 2026).
- **Contribution Slug:** `2026-12-03_topological_full_group_outer_aut_rigidity`
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact verifier: `src/verify_topological_full_group_outer_aut_rigidity.py` (`python -W error`, `OVERALL: ALL PASS`, `706 ms`, SHA-256 `04a00760c608b512ec2516e133ae0ccc2c70203cc6a346f41d21ff9124881972`)
  - Certificate: `certificates/topological_full_group_outer_aut_rigidity_cert.json`
  - Zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization: `lean/TopologicalFullGroupOuterAutRigidity.lean` (`20/20` theorems, `1.93 s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `6` completely axiom-free `[]`)

---

## 1. Main Sharpenings & Obstruction Theorems

### 1.1 Base-Parity Obstruction Theorem for $\operatorname{Out}(\mathcal{K}_m)$ (Sharp Companion to Prop. 5.5)

Bruce & Takeishi build their realisation theorem (Theorem A) on the algebraic-action groupoid
$$\mathcal{K} = \mathcal{K}_2 = (\mathbb{Z}[1/2] \rtimes L_2) \ltimes \mathbb{Z}_2, \qquad L_2 = \{\pm 1\} \times 2^{\mathbb{Z}},$$
proving $\operatorname{Out}(\mathcal{K}_2) = \{e\}$ (`Proposition 5.5`). Replacing $2$ by an arbitrary integer base $m \ge 2$ yields $\mathcal{K}_m = (\mathbb{Z}[1/m] \rtimes L_m) \ltimes \mathbb{Z}_m$ with $L_m = \{\pm 1\} \times m^{\mathbb{Z}}$, where a sharp **parity obstruction** appears:

1. **Torsion-locus expansion for odd $m$:** A point $x \in \mathbb{Z}_m$ carries $2$-torsion $(b, -1, x) \in \operatorname{Iso}(\mathcal{K}_m)$ iff $2x = b \in \mathbb{Z}[1/m] \cap \mathbb{Z}_m = \mathbb{Z}$. For $2 \mid m$, $2$ is a non-unit in $\mathbb{Z}_m$, forcing $x \in \mathbb{Z}$. For $2 \nmid m$, $2 \in \mathbb{Z}_m^\times$, so every half-integer $x \in \frac{1}{2}\mathbb{Z} \subset \mathbb{Z}_m$ satisfies both $(2x, -1, x) \in \operatorname{Iso}(\mathcal{K}_m)$ and $((1-m)x, m, x) \in \operatorname{Iso}(\mathcal{K}_m)$, expanding the $2$-torsion locus to the index-$2$ superlattice $\frac{1}{2}\mathbb{Z}$.
2. **Explicit order-$2$ outer automorphism for every odd $m \ge 3$:** Define
   $$\Phi_{1/2}(b, s, x) := \Bigl(b + \frac{1-s}{2},\; s,\; x + \frac{1}{2}\Bigr).$$
   Because $m$ is odd, $m^k \pm 1$ is always even (`odd_power_sub_and_add_one_even`), so $(1-s)/2 \in \mathbb{Z}[1/m]$ for every $s = \pm m^k \in L_m$. It obeys the exact groupoid coboundary law (`half_shift_coboundary_identity`):
   $$\Bigl(b_1 + \frac{1-s_1}{2}\Bigr) + s_1\Bigl(b_2 + \frac{1-s_2}{2}\Bigr) = (b_1 + s_1 b_2) + \frac{1 - s_1 s_2}{2}.$$
   Its square satisfies $\Phi_{1/2}^2 = \operatorname{Ad}_{(1,1)} \in \operatorname{Inn}(\mathcal{K}_m)$ (`half_shift_square_is_unit_translation`), yet $\Phi_{1/2} \notin \operatorname{Inn}(\mathcal{K}_m)$ because $2 \nmid m^k$ (`half_not_in_Z_inv_odd`), so $1/2 \notin \mathbb{Z}[1/m]$.
3. **Denominator-$2$ uniqueness (`translation_outer_denom_divides_two`):** Any rational shift $\delta = u/v$ ($\gcd(u,v) = \gcd(v,m) = 1$) defining a translation automorphism $\Phi_\delta(b,s,x) = (b + (1-s)\delta, s, x+\delta)$ must satisfy $(1 - (-1))\delta = 2\delta \in \mathbb{Z}[1/m]$, forcing $v \mid 2$. Together with `even_base_contains_half`, the translation outer-automorphism quotient is
   $$\operatorname{Out}_{\mathrm{trans}}(\mathcal{K}_m) = \bigl(\tfrac{1}{2}\mathbb{Z} + \mathbb{Z}[1/m]\bigr)/\mathbb{Z}[1/m] \cong \begin{cases} \{1\} & \text{if } 2 \mid m, \\ \mathbb{Z}/2\mathbb{Z} & \text{if } 2 \nmid m. \end{cases}$$
   In particular, among all primes $p$, **$p = 2$ is uniquely trivial** ($\operatorname{Out}(\mathcal{K}_2) = \{e\}$), whereas $\operatorname{Out}(\mathcal{K}_p) \cong \mathbb{Z}/2\mathbb{Z}$ for every odd prime $p \ge 3$.
4. **Universal contracting reflection factorization (Prop. 6.1 generalized to all $m \ge 2$):** At any $z_0 \in \mathbb{Z}$, the reflection $\gamma = (2z_0, -1, z_0)$ factors as $\gamma = \tau^{-1}(\tau\gamma)$ with contracting generators $\tau = ((1-m)z_0, m, z_0)$ and $\tau\gamma = ((1+m)z_0, -m, z_0)$ (`reflection_contracting_factorization`), with exact $n$-th iterate $\pi^n(z) = z_0 + s^n(z - z_0)$ (`affine_fixed_point_iterate`).

### 1.2 Exact CRT $2$-Valuation Law for Rational Isotropy Generators (Sharpening Lemma 5.3)

For $x = m/n \in (\mathbb{Q}\setminus\mathbb{Z}) \cap \mathbb{Z}_2$ with odd $n \ge 3$ and $\gcd(m,n) = 1$, Lemma 5.3 splits $\mathcal{K}_x^x \cong \mathbb{Z}$ into signed Type $-$ (generator $-2^{\operatorname{ord}_n(2)/2}$ when $-1 \in \langle 2 \rangle \le (\mathbb{Z}/n\mathbb{Z})^\times$) and unsigned Type $+$ (generator $+2^{\operatorname{ord}_n(2)}$ otherwise). Writing $n = \prod_{i=1}^t q_i^{e_i}$:
$$-1 \in \langle 2 \rangle \le (\mathbb{Z}/n\mathbb{Z})^\times \iff \exists r \ge 1,\; \forall i \in \{1,\dots,t\},\; v_2\bigl(\operatorname{ord}_{q_i^{e_i}}(2)\bigr) = r.$$

- **Exact Prime Mod-8 Classification:** $100\%$ of primes $q \equiv 3, 5 \pmod 8$ are Type $-$; $100\%$ of primes $q \equiv 7 \pmod 8$ are Type $+$; primes $q \equiv 1 \pmod 8$ split (smallest Type $-$: `[17, 41, 97, 113, 137]`; smallest Type $+$: `[73, 89, 233, 337]`).
- **Composite Obstruction Witness:** $n = 15 = 3 \cdot 5$ is Type $-$ at $3$ ($v_2(2) = 1$) and Type $-$ at $5$ ($v_2(4) = 2$), yet $v_2(2) \neq v_2(4)$ forces $n = 15$ to be Type $+$ ($\operatorname{ord}_{15}(2) = 4$, $2^2 \equiv 4 \not\equiv -1 \pmod{15}$).
- Exhaustively verified on all $250$ odd integers $3 \le n \le 501$ (`101` Type $-$, `149` Type $+$, `0` discrepancies), plus Lean 4 theorems `isotropy_signed_generator_integrality`, `isotropy_unsigned_generator_integrality`, `isotropy_signed_implies_square_one`, and `isotropy_crt_signed_iff`.

### 1.3 Constructive $D_H$ Group Theory & Exhaustive Finite Simple Audit on $H = A_5$ (Lemmas 4.2–4.5)

For $D_H = (H \times H) \rtimes \mathbb{Z}/2\mathbb{Z}$ acting on $H$ via $((s,t),\mathfrak{f}^\varepsilon)\cdot i = s i^{(-1)^\varepsilon} t^{-1}$:
- Formalized abstractly for arbitrary groups $G$ (all completely axiom-free `[]` or `[propext]`): left group action law (`dh_action_law_abstract`), flip-square law `((s,t), true)^2 = ((st, ts), false)` (`dh_flip_square_formula`), non-flip fixed-point coset $\operatorname{Fix}(s,t,0) = C_G(s)k$ (`dh_nonflip_fixed_point_coset`), involution-flip fixed-point set $\operatorname{Fix}(s,s^{-1},1) = s\{u : u^2=e\}$ (`dh_involution_flip_fixed_point`), and $\operatorname{Aut}(G)$-normalization plus $\operatorname{Aut}(G) \cap D_G = \operatorname{Inn}(G)$ for every non-abelian $G$ (`dh_aut_normalizes_and_intersects_inn`).
- **Exhaustive $H = A_5$ audit (`7,200` elements of $D_{A_5}$):** $100\%$ faithful & transitive action; exact max non-identity centralizer $|C_{A_5}(s)| = 5$ giving $\min_{\text{non-flip}} |M_g| = 55 = \frac{11}{12}|A_5|$; exact involution-plus-identity count $|\{u : u^2=e\}| = 16$ giving $\min_{\text{flip}} |M_g| = 44 = \frac{11}{15}|A_5|$; exact intersection $\operatorname{Aut}(A_5) \cap D_{A_5} = \operatorname{Inn}(A_5)$ (`60`), full $7{,}200$-element normalization by outer conjugation, and $|D_{A_5}\operatorname{Aut}(A_5)| / |D_{A_5}| = 14{,}400 / 7{,}200 = 2 = |\operatorname{Out}(A_5)|$. Also verified the sharp Burnside involution ceiling on $D_8$ ($6/8 = 3/4 \implies \min |M_g| = 2$).

### 1.4 Galois Rigidity, Diagonal Monomial Rigidity & BKT Homology (Theorem B, Lemmas 6.9 & 8.1, Prop. 2.8)

- **Zero-axiom Lean 4 formalizations:** `galois_affine_on_ideal_forces_id` (Lemma 8.1: affine action on $\{0, x, x^2\}$ with $x \neq 0, a \neq 0$ in an integral domain forces $b=0, a=1$) and `galois_equivariance_collapse` (Theorem B Eqs. (8.1)–(8.4): additive $\beta$ with invertible $\beta(1)$ and $\beta(ax)=\alpha(a)\beta(x)$ forces $\alpha_0(a)=\beta(a)\beta(1)^{-1}$ to be a unital ring endomorphism agreeing with $\alpha$).
- **Diagonal monomial rigidity (`diagonal_distinct_eigenvalue_monomial`):** distinct diagonal eigenvalues $d_j \neq d_i$ (as in $\operatorname{diag}(2, 2^2, \dots, 2^n)$ of Lemma 6.9) force off-diagonal eigenvector entries $v_j = 0$.
- Verified over $\mathbb{Q}(\sqrt{2})$ (`625` equivariance pairs), non-Galois $\mathbb{Q}(\sqrt[3]{2})$ (`1` root in box), $\mathbb{Q}(\sqrt{2},\sqrt{3})$ ($V_4$), $\mathbb{Q}(\zeta_5)$ ($C_4$), and BKT sign-coinvariants $H_1 = \mathbb{Z}$ ($S \subseteq \mathbb{Z}_{>0}$) vs $\mathbb{Z}/2\mathbb{Z}$ ($S \cap -\mathbb{Z}_{>0} \neq \emptyset$).

---

## 2. Lean 4.36.0 Theorem Summary (`20 / 20`, `0 sorry`, `0 Classical.choice`)

| # | Lean 4 Theorem | Paper Link / Sharpening | Axioms |
|---|---|---|---|
| 1 | `half_shift_coboundary_identity` | Base-parity $\Phi_{1/2}$ coboundary law | `[propext, Quot.sound]` |
| 2 | `odd_power_sub_and_add_one_even` | Odd-base integrality of $(1 \mp m^k)/2$ | `[propext, Quot.sound]` |
| 3 | `half_shift_square_is_unit_translation` | $[\Phi_{1/2}]^2 = [\operatorname{Ad}_{(1,1)}] = 1$ | `[propext, Quot.sound]` |
| 4 | `half_not_in_Z_inv_odd` | $1/2 \notin \mathbb{Z}[1/m]$ for odd $m$ ($\Phi_{1/2}$ outer) | `[propext, Quot.sound]` |
| 5 | `even_base_contains_half` | $1/2 \in \mathbb{Z}[1/m]$ for even $m$ (Prop. 5.5) | `[propext, Quot.sound]` |
| 6 | `translation_outer_denom_divides_two` | Unique denominator $v \mid 2$ for $\operatorname{Out}_{\mathrm{trans}}(\mathcal{K}_m)$ | `[propext, Quot.sound]` |
| 7 | `reflection_contracting_factorization` | Universal $m$-adic reflection factorization (Prop. 6.1) | `[propext, Quot.sound]` |
| 8 | `affine_fixed_point_iterate` | Exact $\pi^n(z) = z_0 + s^n(z-z_0)$ (Prop. 6.1) | `[propext, Quot.sound]` |
| 9 | `isotropy_signed_generator_integrality` | Lemma 5.3 Type $-$ integrality | `[propext]` |
| 10 | `isotropy_unsigned_generator_integrality` | Lemma 5.3 Type $+$ integrality | `[propext]` |
| 11 | `isotropy_signed_implies_square_one` | $n \mid (2^\ell+1) \implies n \mid (2^{2\ell}-1)$ | `[propext, Quot.sound]` |
| 12 | `isotropy_crt_signed_iff` | Exact CRT law for $2^\ell \equiv -1 \pmod{q_1 q_2}$ | `[propext, Quot.sound]` |
| 13 | `dh_action_law_abstract` | Left group action $D_G \curvearrowright G$ | `[]` (axiom-free) |
| 14 | `dh_flip_square_formula` | $((s,t),\mathfrak{f})^2 = ((st,ts),1)$ (Lem. 4.2) | `[]` (axiom-free) |
| 15 | `dh_nonflip_fixed_point_coset` | $\operatorname{Fix}(s,t,1) = C_G(s)k$ (Lem. 4.2) | `[]` (axiom-free) |
| 16 | `dh_involution_flip_fixed_point` | $\operatorname{Fix}(s,s^{-1},\mathfrak{f}) = s\{u:u^2=e\}$ (Lem. 4.2) | `[]` (axiom-free) |
| 17 | `dh_aut_normalizes_and_intersects_inn` | $\operatorname{Aut}(G)$ normalizes $D_G$, $\operatorname{Aut}\cap D_G = \operatorname{Inn}$ (Lem. 4.5) | `[propext]` |
| 18 | `galois_affine_on_ideal_forces_id` | Ideal-affine rigidity $b=0, a=1$ (Lem. 8.1) | `[]` (axiom-free) |
| 19 | `galois_equivariance_collapse` | Equivariance-to-Galois collapse (Thm. B) | `[]` (axiom-free) |
| 20 | `diagonal_distinct_eigenvalue_monomial` | Distinct-eigenvalue monomial rigidity (Lem. 6.9) | `[propext, Quot.sound]` |
