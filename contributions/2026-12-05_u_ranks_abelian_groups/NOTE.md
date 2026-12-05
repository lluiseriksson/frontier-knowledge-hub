# arXiv:2611.41183 — On U-Ranks of Superstable Expansions of Finitely Generated Abelian Groups

- **Author**: Marco Gioiello
- **arXiv ID**: `2611.41183` (math.LO)
- **Contribution Directory**: `contributions/2026-12-05_u_ranks_abelian_groups/`
- **Lean Theorems Added**: `20` (cumulative MSI hub total: `8,880`, zero `sorry`, zero warnings, zero `Classical.choice`/`Quot.sound`)

## Core Results Verified
1. **Exact $U$-Ranks from Vaporous Expansions (`introth3`, `urt`)**: Let $\mc{Q}$ be any superstable structure whose universe is a vaporous set of integers (super-exponential growth $a_{n+1}/a_n \to \infty$ and eventually constant residues $\bmod\, m$, e.g., $n!$). Then $(\mathbb Z, +, \mc{Q})$ is superstable with $U$-rank $\omega^\alpha$, where $\alpha$ is least such that $\omega^\alpha > U(\mc{Q})$ when $U(\mc{Q})$ is attained, and least such that $\omega^\alpha \ge U(\mc{Q})$ when $U(\mc{Q})$ is unattained.
2. **Realizing $\omega^\alpha$ via a Single Unary Predicate (`introt1`, `zth`)**: Encoding a superstable symmetric graph of unattained $U$-rank $\omega^\alpha$ ($\alpha < \omega_1$) onto a factorial vaporous set $A$ produces a unary expansion $(\mathbb Z, +, A)$ with $U((\mathbb Z, +, A)) = \omega^\alpha$, partially answering Conant's question on $\operatorname{Uspec}((\mathbb Z,+))$.
3. **Finitely Generated Abelian Groups ($\mathbb Z^n \oplus H$) (`introth2`, `1047`, `1046`, `1045`)**: Every superstable expansion $M$ of $\mathbb Z^n \oplus H$ ($H$ finite) satisfies $U(M) = U(M|\mathbb Z^n)$, has finite $U$-rank $\le n$ or infinite CNF of $\le n$ terms $\omega^{\alpha_1}k_1 \oplus \dots \oplus \omega^{\alpha_t}k_t$ ($t \le n$), and realizes every countable $\omega^{\alpha_1}\oplus\dots\oplus\omega^{\alpha_t}$ ($t=n$ or $0<t<n$ with some $\alpha_i=0$) in a finite signature.
4. **Profinite Independence Sieve & Fundamental Polynomials (`satpr`, `pr1`, `lemma2`)**: Saturated models have the form $\hat{\mathbb Z} \oplus \kappa \mathbb Q_1 \oplus \kappa \mathbb Q_2$ with $\bar F$ forming a $\mathbb Q$-basis of $\kappa \mathbb Q_2$ and infinitely many independent divisible vectors in $\kappa \mathbb Q_1$ constructed by prime-partition CRT congruences (`Claim thefirstclaim`, `Claim 2313`).
   - *TeX errata noted in `Claim 2313` (`lines 704, 716`)*: Line 704 writes `a_n \equiv a+1` and `p \notin C_{n+1} \cup C_n` where the congruence proof (line 728) uses `c_n \equiv a+1` for `p \in C_{n+1} \setminus C_n`; line 716 writes `d_{i'(j')-a}` for `(d_{i'(j')} - a)`.

## Independent Computational & Formal Audit
- **Zero-Float Exact Verifier (`verify_u_ranks_abelian_groups.py`)**:
  - Audits vaporous sequences (`(n+1)!` and shifted `(n+1)!+5`): super-exponential ratio bounds, eventual modulus stabilization, and Lemma `2352` finite-solution separation bounds across linear forms.
  - Synthesizes an explicit CRT witness of `Claim thefirstclaim` over nested prime sets $A_0 \subset A_1 \subset A_2 \subset A_3$ and checks non-vanishing $\sum m_j a_{i(j)} + z \ne 0$ via discriminating primes across `400+` linear combinations.
  - Simulates $F$-normal form variable elimination $k' f - k f' = 0$ (`lem:pr1`) and exact recursive Cantor Normal Form arithmetic (including Hessenberg natural sum $\oplus$, $\alpha + \beta \le \alpha \oplus \beta$, `Fact f3n`, and `Theorem urt` attained/unattained suprema).
- **Constructive Lean 4.36.0 (`URanksAbelianGroups.lean`)**:
  - 20 constructive theorems covering factorial positivity, super-linear growth, divisibility invariance `m ≤ n+1 → m ∣ fact (n+1)`, vaporous linear gap domination, `Claim thefirstclaim` both modular congruence branches, $F$-normal form $x$-cancellation identity, finite subgroup $U$-rank equality `U(H)+0 ≤ U(G) ≤ U(H)+0`, CNF Hessenberg bounds, and Berline quotient additivity.
