# Cycle #185 — Kernel-Invariance & Public-Key Coset-Linearization Attack, Odd-Prime Kernel Collapse ($K = \{0\}$), Normalizer Keyspace Collapse, and Lean 4 Verification of `arXiv:2612.03567`

- **Source paper:** Dean Crnković and Andrea Švob, *"McEliece-type cryptosystem based on propelinear codes"*, [arXiv:2612.03567](https://arxiv.org/abs/2612.03567) (`math.CO` / `cs.CR`).
- **Artifacts in this bundle:**
  - Pure-stdlib zero-float exact verifier & attack demo: [`src/verify_propelinear_mceliece_sharp.py`](src/verify_propelinear_mceliece_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, `0.14s`).
  - Deterministic SHA-256 certificate: [`certificates/propelinear_mceliece_sharp_cert.json`](certificates/propelinear_mceliece_sharp_cert.json) (`8566a5f171499c6bfa138c1fce4e9b816213ce13c9c3b180246828f0eb4f1eee`).
  - Zero-dependency Lean 4.36.0 formalization (20 theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**): [`lean/PropelinearMcElieceSharp.lean`](lean/PropelinearMcElieceSharp.lean).

---

## 1. Sharp Cryptanalytic & Structural Theorems on `arXiv:2612.03567`

1. **Kernel-Invariance & Additive-Coset Linearization Attack (`sharp_kernel_invariance_universal`, `sharp_additive_coset_decomposition_universal`, `sharp_public_key_coset_attack_soundness_universal`):**
   Because Alice's public key $G' = S * f([G \mid G_p]) = [G'_{\mathrm{vec}} \mid G'_{\mathrm{perm}}]$ publishes the conjugated permutations $\pi'_i = f \pi_{h_i} f^{-1}$, an attacker directly observes the homomorphism $\phi : C'^* \to \Pi' = \langle \pi'_1, \dots, \pi'_k \rangle$:
   - **Universal Kernel-Invariance:** For **every** abelian propelinear code $C^*$ and every $(y, \pi_y) \in C^*$, $(x, \mathrm{id}) \in K = \ker(\phi)$, commutativity forces $y \oplus \pi_y(x) = x \oplus y \implies \mathbf{\pi_y(x) = x}$ identically! Hence every kernel codeword is constant on every $\Pi$-orbit.
   - **Additive-Coset Decomposition:** Consequently $y \star x = y \oplus x$, so $C'$ is a disjoint union of $|\Pi'|$ **ordinary binary additive cosets** $y_j \oplus K'$ of the binary linear code $K' = \ker(\phi)$ — **both $K'$ and all $|\Pi'|$ coset representatives are publicly extractable from $G'$** via $\mathbb{F}_p$-RREF.
   - **Public-Key Attack Demonstration:** On $C^*_{16}$ ($n = 16, \dim = 5, d_{\min} = 8, t = 3$), our attacker uses **ONLY `(G', t)`** (ZERO access to secret `(S, f)`!), extracts the 3-dimensional linear kernel $K'$ and 4 additive cosets, and **recovers `32 / 32` (`100%`) of encrypted plaintexts**!
2. **Odd-Prime Kernel Collapse & Fixed-Point Vanishing (`sharp_odd_prime_kernel_collapse_universal`, `sharp_odd_prime_fixed_point_vanishing_universal`):**
   For **any** binary propelinear code of odd prime exponent $p = 2m + 1 \ge 3$:
   - Every $(x, \mathrm{id}) \in \ker(\phi)$ satisfies $(2m + 1) * (x, \mathrm{id}) = (x, \mathrm{id}) = e^* \implies x = 0$, so **$\ker(\phi) = \{0\}$** and $\phi : C^* \hookrightarrow S_n$ is injective ($\Pi \cong C_p^k \le S_n$, forcing rate $k/n \le 1/p$!).
   - Every codeword $(x, \pi_x)$ vanishes identically on all fixed points of $\pi_x$ and has even weight on every $p$-cycle (hence even total weight). Illustrated by an explicit sharp rate-$1/3$ exponent-$3$ code $C_3$ (`kernel_exponent3_sharp_rate_code_certified`).
3. **Normalizer Keyspace Collapse (`sharp_normalizer_keyspace_collapse_exact` — Refuting Section 7's "$n!$" Claim):**
   Because $G'$ exposes $\Pi' = f \Pi f^{-1}$, $f$ is restricted to the normalizer coset of size $|N_{S_n}(\Pi)| \ll n!$. For Example 1 ($C^*_{2^k}$, $m = n/4$ orbits of size $4$ under diagonal $V_4$), $|N_{S_n}(\Pi_{2^k})| = 6 \cdot 4^m \cdot m!$:
   - $n = 8$: `8! = 40,320` collapses to `192` (**`210×`** smaller).
   - $n = 16$: `16! = 20,922,789,888,000` collapses to `36,864` (**`567,567,000×`** smaller!).
   - $n = 64$: `64!` (`296` bits) collapses to `6 · 4^16 · 16!` (`79` bits — a **`10^{65}\times`** collapse!).

---

## 2. Complete Algebraic & Sylvester Hadamard Verification (`k = 2..5` & Lean 4)

- Verified ALL algebraic results of `arXiv:2612.03567` universally in Lean 4.36.0 (`perm_act_xor_linear_universal`, `semidirect_mul_assoc_universal`, `semidirect_identity_and_inverse_universal`, Lemma 1 `lemma1_inverse_reversal_and_abelian_universal`, Theorem 1 `theorem1_scalar_distributivity_universal`, `scalar_mul_assoc_universal`, Theorem 3 `theorem3_exponent_two_fixed_and_involutive_universal`, Section 5 automorphism & matrix commutation, and Theorem 4 decryption correctness).
- Audited Example 1 / Table 1 for $C^*_{2^k}$ ($k = 2, 3, 4, 5$ in Python; $C^*_4, C^*_8$ in pure Lean kernel `decide`): exact length $2^k$, $2^{k+1}$ codewords, $d_{\min} = 2^{k-1}$, $(C_{2^k}, \star) \cong C_2^{k+1}$, $\Pi_{2^k} \cong C_2^2$, full propelinear iff $k = 2$.
