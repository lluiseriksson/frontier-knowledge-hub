# Chase Vogeli (arXiv:2510.25763) — Derived Induction Theory for the K-Theory of Modular Group Algebras

- **Source:** [arXiv:2510.25763](https://arxiv.org/abs/2510.25763) (`kstmod-arxiv.tex`)
- **Author:** Chase Vogeli
- **Domain:** Modular Representation Theory, Equivariant K-Theory & Spectral Green Functors

## Core Results

1. **$p$-Isolated Induction Theorem (`thm:main`, `thm:mainOrb`):**
   A finite group $G$ is *$p$-isolated* if $G$ has no element of order $pq$ for any prime $q \neq p$. For a finite field $k$ of characteristic $p$ and a $p$-isolated group $G$, Vogeli proves:
   - $K_n(kG; \mathbb{Z}_p) \cong \operatorname{colim}_{G/H \in \mathcal{O}_p(G)} K_n(kH; \mathbb{Z}_p)$ ($n > 0$);
   - If a Sylow $p$-subgroup $S \le G$ is trivial-intersection (TI), this reduces to Weyl coinvariants $K_n(kG; \mathbb{Z}_p) \cong K_n(kS; \mathbb{Z}_p)/W$ with $W = N_G(S)/S$.
2. **Singular K-Theory Spectral Green Functor (`thm:Green`, `thm:defbase`, `cor:boundary`):**
   Exhibits $\mathrm{K}^{\mathrm{sg}}_G(k) : G/H \mapsto K(\mathrm{stmod}(kH))$ (the Cartan cofiber of $K(kH) \to G(kH)$) as a *spectral Green functor* via Barwick–Glasman–Shah bicartesian fibrations, reducing spectrum-level induction (via Mathew–Naumann–Noel) to $\underline{\pi}_0$-induction and identifying $\partial: K^{\mathrm{sg}}_{n+1}(kG) \xrightarrow{\sim} K_n(kG; \mathbb{Z}_p)$ ($n > 0$).
3. **Explicit Order-$p$ Sylow Calculations (`thm:Sylp`):**
   When $G$ is $p$-isolated with $|S| = p$, for $n > 0$:
   $$K_n(kG; \mathbb{Z}_p) \cong \begin{cases} k^{\frac{p-1}{|W|} i} & n = 2i - 1 > 0, \\ 0 & \text{otherwise}, \end{cases}$$
   computing $p$-adic $K$-theory explicitly for $D_n$ ($n$ odd, $p=2$), $D_p$, $\Sigma_n$ ($n \le p+1$), $A_n$ ($n \le p+2$), $\mathrm{AGL}_1(p)$, and $\mathrm{PSL}_2(p)$.

## Verification Summary

- `verify_vogeli_derived_induction_modular_k_theory.py`: Exact finite-group verification directly on element multiplication tables: constructs $D_5, D_7$ ($p=2$), $D_5, D_7$ ($p$ odd), $\mathrm{AGL}_1(5)$, $A_4$, $A_5$, and $\mathrm{PSL}_2(5)$ ($|G|=60$, acting via Möbius maps on $\mathbb{P}^1(\mathbb{F}_5)$), computes exact element orders to certify $p$-isolation (zero elements of order $pq$), computes Sylow normalizer & Weyl index $|W|$ directly, verifies $|W| \mid (p-1)$, and checks `thm:Sylp` odd-degree vector-space dimensions $\frac{p-1}{|W|} i$ and even-degree vanishing.
- `VogeliDerivedInductionModularKTheory.lean`: 20 Lean 4.36.0 theorems formalizing Cartan boundary shift `n + 1`, odd stem indexing `2*i - 1`, Weyl divisibility `(p - 1) = w * k`, $p$-isolated Frobenius index bounds, and $D_n / A_4 / A_5 / \mathrm{PSL}_2(p)$ group orders (zero bad axioms, zero `omega`).
