# arXiv:2608.20900 — The Ştefan Spectral Sequence is Multiplicative

- **Authors:** Liyu Liu, Hongguang Nie, Guodong Zhou, Ruipeng Zhu
- **Domain:** `math.KT` / `math.QA` / `math.RA` (`Hopf Algebras`, `Hochschild Cohomology`)
- **Theorem Count Added:** 20 (Standalone Lean 4.36.0, zero axioms beyond standard core)

## Main Results
- **Functorial multiplicative spectral sequences (`Theorem thm:construction`):** Introduces graded, dg, and filtered dg lax monoidal functors over monoidal categories, showing each filtered or bicomplex lax monoidal functor induces multiplicative spectral sequences converging to cohomology.
- **Strict associative exterior products on bar resolutions (`Theorem thm: isom of bicomplexes compatible with associative cup products`):** Using relative one-sided bar resolutions $B_\bullet(\mathbf{k};H;H)$ and $B_\bullet^{A^{\mathrm{op}}}(\Gamma;\Gamma;A)$ with coassociative diagonal maps, proves $\Phi_N^{\bullet,\bullet}: \mathrm{Hom}_H(L_\bullet,\mathrm{Hom}_{A^e}(K_\bullet,N)) \cong \mathrm{Hom}_{B^e}(L_\bullet\otimes_H(B^e\otimes_{A^e} K_\bullet),N)$ intertwines associative cup products.
- **Multiplicativity of the Ştefan spectral sequence:** Comparing with Ştefan's construction via Künzer's theorems shows $E_2^{p,q} = H^p(H, \mathrm{HH}^q(A, N)) \Rightarrow \mathrm{HH}^{p+q}(B, N)$ is functorially multiplicative for every faithfully flat $H$-Galois extension, yielding new multiplicativity for strongly graded and crossed-product algebras.
