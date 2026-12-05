# Prime-Level Congruence Rigidity for $\mathrm{SL}_2(\mathbb{F}_q[t])$ (`arXiv:2611.36895`)

- **Paper:** Sanghoon Kwon (Catholic Kwandong University), *Prime-level congruence rigidity for $\mathrm{SL}_2(\mathbb{F}_q[t])$* (`arXiv:2611.36895`).
- **Core Results Formalized:**
  1. **Defect Ideal & Bijection $\mathrm{Good}(L) \leftrightarrow \mathrm{Target}(L)$ (`thm:main`, `eq:defect`, `eq:generator`):**
     For any Reiner automorphism $\Phi_L$ fixing $\mathrm{SL}_2(\mathbb{F}_q)$ and mapping $u(f) \mapsto u(L(f))$ ($L \in \mathscr{R}_q$), the multiplicative defect ideal $\mathfrak{D}_L = (\Delta_L(f,g)) = (L(t^n) - L(t)^n \mid n \ge 2) = (d_L)$ governs prime-level congruence images: $\Phi_L(\Gamma(p)) = \Gamma(s_p)$ with $\deg p = \deg s_p$ (`s_p | d_L`), yielding $\sum_{p \in \mathrm{Good}(L)} \deg p = \deg \mathrm{rad}(d_L) \le \deg D$ for every nonzero defect $D$, and infiniteness $\iff \mathfrak{D}_L = 0 \iff L(f)(t) = f(at+b)$.
  2. **Exact Prescribed Finite Sets of Good Primes & Infinitely Many Congruence Rigidity (`prop:exact`, `ex:two`, `cor:main`):**
     Writing $L = \sigma \circ M$ ($M(t^m) = t^m + r$) realizes every prescribed finite prime set $\mathcal{P}$ with equality $\deg r = \sum_{p \in \mathcal{P}} \deg p$ (e.g., over $\mathbb{F}_2$, $\mathrm{Good}(M) = \{t, t+1\}$ for $r = t(t+1), m=3$, or $\mathrm{Good}(L) = \{t\} \mapsto \mathrm{Target}(L) = \{t+1\}$ for $r=t, m=2, \sigma(t)=t+1$). Normalizing arbitrary $\alpha = \delta \circ \Phi_L$ via Bruhat–Tits vertex stabilizers proves standard rigidity whenever $\alpha(\Gamma(p))$ is congruence for infinitely many $p$.
  3. **Congruence-Dense Prime-Level Images & Bruhat–Tits Orbit of $\Gamma(t)$ (`cor:density`, `prop:family`):**
     When $q^{\deg p} \ge 4$, any noncongruence image $\alpha(\Gamma(p))$ has congruence closure $\mathrm{cl}_{\mathrm{cong}}(\alpha(\Gamma(p))) = \mathrm{SL}_2(A)$. On the Bruhat–Tits tree $T$, every member $H_\ell = \ker(r_\ell)$ in the $\operatorname{Aut}(\Gamma)$-orbit of $\Gamma(t)$ shares the quotient graph of groups ($1$ depth-0 vertex, $q+1$ rays, vertex group $(\mathbb{F}_q, +)^n$ at depth $n \ge 1$, deeper edge index $q$) and is congruence iff $\ell = \mathrm{ev}_c$.
- **Artifacts:**
  - Exact finite-field polynomial & matrix verifier: `verify_sl2_fq_t_congruence_rigidity.py`
  - Zero-axiom Lean 4 formalization: `Sl2FqTCongruenceRigidity.lean`
