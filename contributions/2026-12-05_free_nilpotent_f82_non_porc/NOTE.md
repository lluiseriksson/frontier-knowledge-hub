# Non-PORC Ideal Counting & Counterexample to Uniformity in Free Nilpotent Groups $F_{8,2}$ (`arXiv:2611.37339`)

- **Paper:** Marcus du Sautoy and Seungjai Lee, *Non-PORC ideal counting in two-generator free nilpotent Lie rings* (`arXiv:2611.37339`).
- **Core Algebraic & Arithmetic Breakthroughs:**
  1. **Refutation of Grunewald–Segal–Smith Uniformity / RFORC Conjecture (`thm:non_uniform`, `thm:p13_nonporc`):**
     The local normal subgroup zeta function $\zeta_{F_{8,2}, p}^{\triangleleft}(s)$ of the $2$-generator class-$8$ free nilpotent group $F_{8,2}$ is **not** rational on residue classes (RFORC). Already at index $p^{13}$, for all sufficiently large primes $p$:
     $$a_{p^{13}}^{\triangleleft}(F_{8,2}) = P_{\mathrm{ord}}(p) + p^{17}(p^2 - 1)(2p - 1)\,N_p,$$
     where $N_p = \#\{z \in \mathbb{F}_p : f(z) = 0\}$ counts roots of the irreducible cubic $f(z) = 4z^3 - 10z^2 - 6z + 9$.
  2. **Graded Ideal Transition & Lazard Isomorphism Non-PORC Count (`thm:class_7`, `thm:class_8`, `thm:graded-orbits`):**
     - Graded ideal counts in $\mathfrak{f}_{c,2}(\mathbb{F}_q)$ are uniform (polynomial in $q$) for $1 \le c \le 7$, and polynomial in $q$ for codimensions $0 \le i < 13$ of $\mathfrak{f}_{8,2}(\mathbb{F}_q)$.
     - At codimension $13$, bracket conditions on quotients $L/K$ of layer dimensions $(2,1,2,2,2,2,1,1)$ ($\sum = 13$) reduce to determinant $-(v+2)f(v)$, producing $a_{q^{13}}^{\triangleleft_{\gr}}(\mathfrak{f}_{8,2}(\mathbb{F}_q)) = P_8(q) + (q^3 - q) N_q$ (`(p^3 - p)N_p` lifts of multiplicity $p^{16}(2p-1)$ over $\mathbb{Z}_p$), and $p^3 + 6p^2 + 52p + 175 + 2N_p$ isomorphism classes of $2$-generated naturally graded Lie algebras / Lazard $p$-groups ($p > 8$) of order $p^{13}$ and class $8$.
  3. **S_3 Galois Non-PORC Proof (`sec:arithmetic`, `prop:nonporc`):**
     $f(z) \equiv 4(z^3 + z + 1) \pmod 5$ has no roots in $\mathbb{F}_5$ (irreducible over $\mathbb{Q}$) and discriminant $\Delta(f) = 46944 = 2^5 \cdot 3^2 \cdot 163 \notin (\mathbb{Q}^\times)^2$, so $\mathrm{Gal}(K/\mathbb{Q}) \cong S_3$. Because $A_3 = [S_3, S_3]$ fixes $K \cap \mathbb{Q}(\zeta_m)$, Chebotarev yields infinitely many primes $p \equiv 1 \pmod m$ with $N_p = 3$ and infinitely many with $N_p = 0$, refuting any PORC/RFORC representation.
- **Artifacts:**
  - Exact discriminant, Witt-dimension, and $\mathbb{F}_p$ root-counting verifier: `verify_free_nilpotent_f82_non_porc.py`
  - Zero-axiom Lean 4 formalization: `FreeNilpotentF82NonPorc.lean`
