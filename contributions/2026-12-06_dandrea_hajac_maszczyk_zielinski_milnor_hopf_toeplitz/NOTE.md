# Milnor Meets Hopf and Toeplitz at the $K$-Theory of Quantum Projective Planes (D'Andrea–Hajac–Maszczyk–Zieliński, `arXiv:2512.08304`)

- **Cycle:** `966`
- **Date:** `2026-12-06`
- **Paper:** *Milnor meets Hopf and Toeplitz at the $K$-theory of quantum projective planes* (`2512.08304v3.tex`)
- **Authors:** Francesco D'Andrea, Piotr M. Hajac, Tomasz Maszczyk, Bartosz Zieliński
- **ArXiv:** `2512.08304` (`math.KT`, `math.OA`, `math.QA`)
- **Primary Lemma:** `dandrea_hajac_maszczyk_zielinski_milnor_hopf_toeplitz`
- **Verification:** `OVH Python (verify_dandrea_hajac_maszczyk_zielinski_milnor_hopf_toeplitz.py, -W error) + Lean 4.36.0 (DAndreaHajacMaszczykZielinskiMilnorHopfToeplitz.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Milnor–Hopf–Galois Clutching Formula (`Theorem thm41`):**
   For any finitely generated projective module associated to a piecewise cleft principal comodule algebra, computes the explicit clutching $K_1$-class directly from the defining representation matrix and realizes the module via an explicit Milnor idempotent.
2. **Quantum Projective Plane $K_0$-Generator Double Equality (`Theorem mainresult`, `maineq`):**
   For the noncommutative tautological and dual tautological line bundle modules $L_{-1}, L_1$ over the multipushout quantum complex projective plane $\mathbb{C}P^2_H$ and the Toeplitz rank-$1$ projection $\mathrm{p} = (0, (1 - ss^*) \otimes (1 - ss^*)) \in C(\mathbb{C}P^2_H)$ ($s^*s = 1$),
   $$[L_1 \oplus L_{-1}] - 2[1] = \partial_{10}([w]) = [\mathrm{p}] \in K_0(C(\mathbb{C}P^2_H)).$$
3. **Purely Quantum Positive Cone Phenomenon:**
   Whereas in the classical Adams ring $K^0(\mathbb{C}P^2) = \mathbb{Z}[x]/(x^3)$ the class $x^2 = [L_1 \oplus L_{-1}] - 2[1]$ has virtual rank $0$ and cannot sit in the positive cone of genuine vector bundles, noncommutative pullback realizations via Toeplitz projections $\mathrm{p}$ place every $K_0$-generator of $C(\mathbb{C}P^2_H)$ strictly inside the positive $K_0$-cone.
