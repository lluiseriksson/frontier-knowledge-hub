# Vanishing Polynomials via FWHT Over $GF(2^m)$: Explicit $L_0 = 0$ Repair, Sublinear Active-Coset Pruning $O(\min(2^m, |E|^2)\log|E|)$, Monic $s_\tau$-Subtraction Eliminating $\omega_{2^\tau}$ & Shortened-RS Subspace Fix (`arXiv:2611.39008`)

- **Target paper & author attribution:** Nianqi Tang, Yunghsiang S. Han & Chao Chen, *Computing Vanishing Polynomials with Fast Walsh-Hadamard Transforms*, `arXiv:2611.39008v1` (2026-11-28). The additive-coset decomposition $GF(2^m) = \bigsqcup_{j=0}^{\eta-1} P_j$ of $K_\tau$ ($2^\tau \ge |E|$), XOR-convolution FWHT evaluation of $\Lambda_j(x)$ (`Algorithm 1`), and $O(2^m \log|E|)$ improvement over Didier's $O(2^m m)$ method (`Algorithm 2`) are due to Tang, Han & Chen.
- **Author of this extension:** Lluis Eriksson (`editor@airr.science`, MSI `knowledge-scout`, Wave O).
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## Summary of Original Repairs & Strict Algorithmic Improvements

1. **Explicit $L_0 := 0$ Repair & `Algorithm 1` Index Fix (Theorem 1):**
   In Tang–Han–Chen's Lemma 1 (line 848), $L_l = \log(\omega_l)$ leaves $L_0 = \log(0)$ undefined in $GF(2^m)$, and `Algorithm 1` (line 880) has an off-by-one loop bound $l = 0, \dots, 2^\tau$ instead of $2^\tau - 1$. We prove that setting $L_0 := 0$ (in fact, any finite integer!) yields the exact discrete logarithm $\log \Lambda_j(\omega_{j\cdot 2^\tau + r}) = \sum_{l=0}^{2^\tau-1} T_l L_{r\oplus l}$ for every $\omega_{j\cdot 2^\tau + r} \in P_j \setminus E_j$, because $T_r = 0$ kills the diagonal $l = r$ term.

2. **Active-Coset Pruning & Full-Coset Constant Shift → Strict Sublinear Complexity $O(\min(2^m, |E|^2)\log|E|)$ (Theorems 3 & 5):**
   `Algorithm 2` (Steps 2–4) iterates over all $\eta = 2^{m-\tau}$ cosets even though at most $s = \#\{j : E_j \neq \emptyset\} \le \min(2^{m-\tau}, |E|)$ cosets are nonempty. Skipping empty cosets immediately tightens the complexity from $O(2^m \tau)$ to
   $$O\!\left(\min\!\left(2^m,\, |E|^2\right)\log|E|\right),$$
   which is **strictly sublinear in $2^m$** whenever $|E| = o(2^{m/2})$ (yielding an exact $2^{m-2\tau}\times$ speedup when $|E| = 2^\tau < 2^{m/2}$). Moreover, full cosets ($|E_j| = 2^\tau$) satisfy $\Lambda_j(x) = s_\tau(x) + s_\tau(\omega_{j\cdot 2^\tau})$, which is **constant** ($= s_\tau(\omega_{j\cdot 2^\tau})$) on $P_0 = K_\tau$ and requires zero FWHT/FFT evaluations.

3. **Monic $s_\tau$-Subtraction Theorem — Eliminating $\omega_{2^\tau}$ and the Extended IFFT (Theorem 4):**
   Because $\Lambda(x)$ is **monic** of known degree $|E| \le 2^\tau$, in the boundary case $|E| = 2^\tau$ the difference $\Lambda(x) - s_\tau(x)$ has degree **strictly $< 2^\tau$** and agrees with $\Lambda(x)$ at every point of $P_0 = K_\tau$ (since $s_\tau|_{K_\tau} \equiv 0$). Therefore a **standard $2^\tau$-point IFFT on $P_0$ alone** recovers $\Lambda(x) = s_\tau(x) + \mathrm{IFFT}_{P_0}(\Lambda|_{P_0})$ identically — completely eliminating evaluation at $\omega_{2^\tau}$ and the extended IFFT of `Algorithm 2` Step 5.

4. **Shortened Reed–Solomon Subspace-Restriction Repair (Theorem 6):**
   The Conclusion's $O(n\log(n-k))$ erasure-decoding claim holds only for full-length RS codes ($n = 2^m$). For shortened RS codes ($n \ll 2^m$) supported in an affine subspace $K_r$ ($n \le 2^r < 2^m$), full-field `Algorithm 2` incurs an exact $2^{m-r}\times$ overhead; restricting coset decomposition to $K_r$ (or using our active-coset pruning) restores $O(2^{\lceil\log_2 n\rceil}\log(n-k))$ complexity.

## Verification Artifacts

- **Zero-float exact $GF(2^m)$ Python verifier:** `src/verify_fwht_vanishing_polynomials_sharp.py` (`python -W error`, AST `0/0/0`, `0.21s`, `SHA256-16: bc637ecf2f2ed0d5`).
- **Lean 4.36.0 formalization:** `lean/FwhtVanishingPolynomialsSharp.lean` (`lean -DwarningAsError=true`, `7/7` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free, `1.5s`).
