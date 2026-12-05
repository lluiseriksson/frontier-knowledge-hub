# Finite $p$-Groups of Class Two with Small Multiple Holomorph (`arXiv:2611.35883`)

- **Paper:** Andrea Caranti (Università degli Studi di Trento), *Finite $p$-groups of class two with a small multiple holomorph II* (`arXiv:2611.35883`).
- **Core Construction & Results Formalized:**
  1. **Baer Construction from Simple Chevalley Lie Algebras (`sec:blueprint`, `lemma:aut-c-is-aut-lie`):**
     For any simple Lie algebra $\mathfrak{g} = \mathfrak{g}_{\mathbb{F}_p}$ ($p > 2$), taking $M \cong (\mathbb{Z}/p^2\mathbb{Z})^{\dim\mathfrak{g}}$ with $M/pM = \mathfrak{g}$ and Baer multiplication $x \cdot y = x + y + \frac{1}{2} p [\bar{x}, \bar{y}] \pmod{p^2}$ produces a finite $p$-group $\mathcal{G}$ of nilpotence class $2$, exponent $p^2$, order $p^{2\dim\mathfrak{g}}$, minimal generators $\dim\mathfrak{g}$, $\mathcal{G}' = Z(\mathcal{G}) = pM \cong \mathfrak{g}$, and $\operatorname{Aut}^c(\mathcal{G}) = \operatorname{Aut}_{\mathrm{Lie}}(\mathfrak{g})$.
  2. **Invariant Trilinear Forms & Type-$A_n$ Parity Elimination (`sec:trilinear`, `thm:algebraic`, `prop:finite`, `cor:bilinear`):**
     Under hypothesis `(Hyp)` ($p \ge 7$ with $p \nmid n+1$ in type $A_n$, or $p=5$ in types $A_1, A_2, A_3, B_2$), non-degeneracy of the normalised Killing form $\tilde{\kappa}$ identifies $\operatorname{Hom}_{\mathfrak{A}}(V \otimes V, V) \cong ((V^\star)^{\otimes 3})^{\mathfrak{A}}$ with dimension $\delta = 2$ (type $A_n, n \ge 2$) or $\delta = 1$ (all other types). In type $A_n$ ($n \ge 2$), transpose involution $\tau(X) = -X^t \in \operatorname{Aut}_{\mathrm{Lie}}(\mathfrak{sl}_{n+1})$ fixes the Lie bracket form $\omega(X,Y,Z) = \operatorname{Tr}([X,Y]Z)$ while negating the symmetric trace form $C(X,Y,Z) = \operatorname{Tr}(XYZ+XZY)$, leaving $\dim \operatorname{Hom}_{\operatorname{Aut}_{\mathrm{Lie}}(\mathfrak{g})}(V \otimes V, V) = 1$.
  3. **Minimal Multiple Holomorph Quotient (`thm:main`):**
     The $(\mathbb{Z}/p^2\mathbb{Z})^\times$ power-map homomorphisms $\eta_d : \mathcal{G} \to (\mathcal{G}, \circ_{[c]})$ ($c \equiv (-1 + d^{-1})/2 \pmod{p}$) generate the full multiple-holomorph quotient $T(\mathcal{G}) = N_{\operatorname{Sym}(\mathcal{G})}(\operatorname{Hol}(\mathcal{G}))/\operatorname{Hol}(\mathcal{G})$ of minimal possible order $|T(\mathcal{G})| = p - 1$ for arbitrarily large Lie rank.
- **Artifacts:**
  - Exact finite-field/Baer-group verifier: `verify_p_group_small_multiple_holomorph.py`
  - Zero-axiom Lean 4 formalization: `PGroupSmallMultipleHolomorph.lean`
