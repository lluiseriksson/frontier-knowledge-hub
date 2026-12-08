# Equidistribution of Toral Packets on Hilbert--Kuga--Sato Varieties (`arXiv:2612.11052`)

- **Paper:** *Equidistribution of Toral Packets on Hilbert--Kuga--Sato Varieties* — Ruida Di, Mengyang Wang, Jie Yang (`math.NT`, `math.DS`).
- **Core results verified:**
  1. **Refutation of Khayutin's principal-genus index estimate (`Proposition A.1` / `eq. (A.1)-(A.2)`):** Under nontrivial level structure, constructing $E = \mathbb Q(\sqrt{-p})$ ($p > 3$, $p \equiv 3 \pmod 4$), $\Lambda = \mathcal O_E$ ($f = 1$), and torsion datum $x = (\sqrt{-p})^{-1}$ of order $p$, exact class-field norm kernel computation gives $[\mathrm{Pic}(\Lambda, x) : \mathrm{Pic}^{pg}(\Lambda, x)] = (p-1)/2$, contradicting the $O(4^{\omega(f \cdot \mathrm{ord}(x))}) = O(4)$ bound for all $p \ge 11$.
  2. **Local norm groups & quadratic Hecke reciprocity (`eq. (A.1)`):** Verified on $(\mathbb Z/p^2\mathbb Z)^\times$ that squaring $(1 + kp)^2 \equiv 1 + 2kp \pmod{p^2}$ is bijective on $1 + p\mathbb Z/p^2\mathbb Z$ for odd primes $p$, while $(\frac{-p}{a}) = (\frac{a}{p})$ cuts out index $2$ in $(\mathbb Z/p\mathbb Z)^\times$ via exact Euler criterion $a^{(p-1)/2} \equiv \pm 1 \pmod p$.
  3. **Hilbert--Kuga--Sato semidirect dynamics (`Section 1.2`):** Verified exact associative group law on $P^r = \mathrm{SL}_2 \ltimes V^{\oplus r}$, norm-one torus $\det \iota(a) = N_{E/F}(a)$ on matrix embeddings, and order discriminant scaling $\Delta(\mathcal O) = \mathrm{Nm}(\mathfrak d_{E/F} \mathfrak f^2)$.
- **Artifacts:**
  - Zero-float class-field counterexample & semidirect verifier: [verify_hilbert_kuga_sato_toral_equidistribution.py](./verify_hilbert_kuga_sato_toral_equidistribution.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [HilbertKugaSatoToralEquidistribution.lean](./lean/HilbertKugaSatoToralEquidistribution.lean)
