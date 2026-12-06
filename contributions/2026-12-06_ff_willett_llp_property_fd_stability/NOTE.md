# Local Lifting Property, Property FD & Stability of Approximate Representations (arXiv:2603.18456)

- **Authors:** Francesco Fournier-Facio (University of Cambridge / ETH Zürich), Rufus Willett (University of Hawaii at Mānoa), *The Local Lifting Property, Property FD, and stability of approximate representations*, arXiv:2603.18456 (`math.GR`, `math.GT`, `math.KT`).
- **Core Results:**
  1. **Very Flexible Stability via LLP + RFD (`Theorem vfs intro`, `Section s:stability`):** Proves that if a countable group $\Gamma$ satisfies Kirchberg's Local Lifting Property (LLP) and Lubotzky–Shalom's Property RFD, then every asymptotic representation $(\phi_n \colon \Gamma \to U_{k_n})$ ($\|\phi_n(gh)-\phi_n(g)\phi_n(h)\| \to 0$) is approximated by corners $v_n^* \pi_n(g) v_n$ of finite-dimensional honest representations $\pi_n \colon \Gamma \to U(H_n)$ with respect to normalized unitarily invariant norms (operator norm, Hilbert–Schmidt norm, Schatten $p$-norms), and under $K$-theoretic/cohomological hypotheses forces complementary honest representations.
  2. **Permanence & New Classes Having Both LP and Property FD (`Theorem intro fd llp`, `Theorem intro thm md`):** Establishes new permanence theorems (LLP closure under amenable extensions; Property FD closure under certain amalgamated free products), proving LP and Property FD (and Kechris's measurable Property `(E)MD`, hence stability in finite actions) for:
     - $3$-manifold groups $\pi_1(M)$ ($\dim M \le 3$);
     - virtually free-by-cyclic groups;
     - one-relator groups with torsion, negative immersions, nontrivial center, or small cancellation;
     - limit groups and right-angled Artin groups on chordal graphs;
     plus LP (without FD) for Baumslag–Solitar $BS(n,m)$ and the Baumslag–Gersten group.
- **Verification Scope:**
  - Exact zero-float integer permutation / amalgamated-group-quotient Python verifier (`verify_ff_willett_llp_property_fd_stability.py`) verifying finite-action stability defects and corner-compression unitarity ($V^* V = I_{k}$) for isometric integer orthogonal inclusions $V \colon \mathbb{Z}^k \hookrightarrow \mathbb{Z}^d$, chordal RAAG commutation relations, Baumslag–Solitar non-Hopfian/LP group relations $a b^m a^{-1} = b^n$ over exact rational diagonal/nilpotent matrices, and finite-index subgroup RFD approximation bounds.
  - Axiom-free Lean 4.36.0 formalization (`FfWillettLlpPropertyFdStability.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
