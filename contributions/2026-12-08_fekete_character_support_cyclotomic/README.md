# Character Supports of Fekete Vectors & Cyclotomic Divisibility (`arXiv:2612.10414`)

- **Paper:** *Character supports of Fekete vectors and criteria for cyclotomic divisibility in Fekete polynomials* — Nguyễn Nhất Huy, Tung T. Nguyen, Nguyễn Duy Tân, Phạm Anh Tú (`math.NT`).
- **Core results verified:**
  1. **Explicit equidistribution counterexample family (`Theorem 1.4`, `Corollary 1.1`, `Example 6.1`):** For $n = 3 \cdot 37 \cdot 67 \cdot 151 = 1{,}122{,}987$ ($4 \equiv 4, 37 \equiv 37, 67 \equiv 4?$, actually $37 \equiv 37, 67 \equiv 4, 151 \equiv 25 \pmod{63}$), using Möbius inclusion-exclusion on the $16$ divisors of $n$, exact residue counts mod $63$ reproduce the polynomial certificate $F_n(x) \equiv 16971\, S_{63,3}(x) + (1 + x^{21} + x^{42})(x + x^2 + x^5 + x^7 + x^{10} + x^{11}) \pmod{x^{63}-1}$, proving $\Phi_{63} \mid F_n$, $\Phi_{21} \nmid F_n$, and non-equidistribution ($\varphi(n) = 712{,}800 \not\equiv 0 \pmod{42}$).
  2. **Four order-$3$ Galois subgroup covering in $U_{63} \simeq C_6 \times C_6$ (`eq. (6.1)`):** Verified $L_0 = \{1,22,43\}$, $L_1 = \{1,4,16\}$, $L_2 = \{1,25,58\}$, $L_3 = \{1,37,46\}$ partition all non-identity elements of the $3$-torsion subgroup $L \simeq C_3 \times C_3$, covering all odd characters.
  3. **Unconditional classification for $n=pq$, $n=pqr$, and $n=6$ parity exception (`Theorem 1.1`, `Theorem 1.2`, `Remark 6.1`):** Verified $F_6(x) = x + x^5 = x \Phi_8(x)$ non-equidistribution and divisibility criteria over exact integer polynomials $\mathbb Z[x]$.
- **Artifacts:**
  - Zero-float Möbius certificate, cyclotomic divisibility & Galois-character verifier: [verify_fekete_character_support_cyclotomic.py](./verify_fekete_character_support_cyclotomic.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [FeketeCharacterSupportCyclotomic.lean](./lean/FeketeCharacterSupportCyclotomic.lean)
