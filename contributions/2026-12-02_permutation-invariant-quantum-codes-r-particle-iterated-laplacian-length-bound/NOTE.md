# Higher-Order $r$-Particle Iterated-Laplacian Length Lower Bound for Permutation-Invariant Quantum Codes (`arXiv:2612.00683`)

- **Original Paper & Author Attribution:** Yu-Xuan Zhang (School of Physics, Nankai University) and Jing-Ling Chen (Theoretical Physics Division, Chern Institute of Mathematics, Nankai University; `chenjl@nankai.edu.cn`), *"Optimal lengths of permutation-invariant quantum codes"*, [`arXiv:2612.00683`](https://arxiv.org/abs/2612.00683) (December 2026).
- **Attribution Boundary:** Zhang and Chen established the exact scaling $n_{\min}(q, K, d) = \Theta_K(d + d^2/(q - 1))$ at fixed logical dimension $K \ge 2$ by converting the permutation-invariant Knill–Laflamme conditions into the iterated-Laplacian identity $\Delta^{n-k} A = 0$ ($k < d$) and applying the first-order ($r = 1$) spherical gradient identity to prove the strict length bound $n > \frac{K-1}{K}\bigl(d + \frac{d^2}{q-1}\bigr)$ (Eq. (119)), certifying optimal qubit lengths $4$ ($d=2$), $7$ ($d=3$), and max distance $5$ at $n = 19$.
- **Our New Sharpening & Machine Verification (Lluis Eriksson, `editor@airr.science`):**
  1. **Pointwise $r$-Particle Coherent-State Lower Bound:** For any permutation-invariant $((n, K, d))_q$ code with projector $P = V V^\dagger$ on $\Sym^n(\mathbb{C}^q)$, overlap matrix $Q(z) = V^\dagger |z^n\rangle\langle z^n| V$, trace $p(z) = \Tr Q(z)$, and $|\phi(z)\rangle = P|z^n\rangle$, Zhang and Chen's own iterated-Laplacian partial-trace identity yields, for every $1 \le r \le n$ and every unit vector $z \in S^{2q-1}$,
     $$\Tr\bigl(Q(z)\,\Delta^r Q(z)\bigr) = 4^r (n)_r^2 \bigl\|(\id_r \otimes \langle z^{n-r}|) P |z^n\rangle\bigr\|^2 \ge 4^r (n)_r^2\, p(z)^2$$
     pointwise (by projecting onto the unit vector $|z^r\rangle \in (\mathbb{C}^q)^{\otimes r}$), directly generalizing the $r = 1$ identity $\int \Tr(Q \Delta Q)\,d\mu = 4n^2 \int p^2\,d\mu + \int |\nabla_S p|^2\,d\mu$ to all orders $r$.
  2. **Exact $r$-Particle Strict Integer Bound Family (All $1 \le r \le n - d$):** Pairing the pointwise lower bound with $\int \Tr(A \Delta^r A)\,d\mu = \int \Tr(Q \Delta^r Q)\,d\mu - \frac{1}{K}\int p \Delta^r p\,d\mu$, the exact spherical-harmonic eigenvalue monotonicity $c_{n,q}(r, \ell) = 4^r (n - \ell)_r (n + \ell + q - 1)_r < c_{n,q}(r, 0)$ for $\ell \ge 1$ (nonconstant $p$), and the harmonic cutoff $A_0 = \dots = A_{d-1} = 0$, every $((n, K, d))_q$ permutation-invariant code with $q, K, d \ge 2$ must satisfy, for **every** $r \in \{1, \dots, n - d\}$,
     $$K (n)_r^2 - (n)_r (n + q - 1)_r < (K - 1) (n - d)_r (n + d + q - 1)_r.$$
     - At $r = 1$, this is **algebraically identical** to Zhang–Chen Eq. (119).
     - At $q = 2$, dividing by $(n)_r(n + 1)_r$ gives the exact telescoping product form
       $$1 - \frac{K}{K - 1}\frac{r}{n + 1} < \prod_{j=0}^{r-1}\left(1 - \frac{d(d+1)}{(n - j)(n - j + 1)}\right).$$
  3. **Unbounded $\Omega(K / \log K)$ Gain Over Zhang–Chen for All $K \ge 3$:** Whereas Zhang–Chen's $r = 1$ lower bound saturates at $\frac{K-1}{K}\bigl(d + \frac{d^2}{q-1}\bigr) < d + \frac{d^2}{q-1}$ as $K \to \infty$, optimizing $r \in \{1, \dots, n - d\}$ strictly improves the lower bound for **every** $K \ge 3$ on qubits (and $K \ge 4$ on qutrits, $K \ge 8$ on $q = 5$) and grows as $\Omega\bigl(\frac{K}{\log K}\, d^2\bigr)$ at $q = 2$ (and $\Omega\bigl(\frac{K^{1/(q-1)}}{\log K}\,\frac{d^2}{q-1}\bigr)$ for general $q$):
     - $q = 2, K = 3, d = 3$: `9 -> 10` (`+1` qubit); $d = 5$: `21 -> 23`; $d = 10$: `74 -> 81`.
     - $q = 2, K = 4, d = 2$: `5 -> 6`; $d = 3$: `10 -> 13` (`1.30x`); $d = 10$: `83 -> 104`.
     - $q = 2, K = 8, d = 3$: `11 -> 24` (`2.18x`); $d = 5$: `27 -> 53` (`1.96x`).
     - $q = 2, K = 16, d = 3$: `12 -> 40` (`3.33x`); $d = 5$: `29 -> 96` (`3.31x`); $d = 10$: `104 -> 327`.
     - $q = 2, K = 32, d = 5$: `30 -> 177` (**`5.90x`**); $d = 10$: `107 -> 584` (**`5.46x`**).
     - $q = 3, K = 16, d = 5$: `17 -> 26` (`1.53x`); $q = 3, K = 16, d = 11$: `68 -> 99` (`1.46x`); $q = 5, K = 16, d = 11$: `39 -> 44`.

## Verification & Artifacts
- Pure-$\mathbb{Q}$ Python verifier: `verify_permutation_invariant_codes_r_particle_bound.py` (`python -W error`, `AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`).
- Lean 4.36.0 formalization: `PermutationInvariantCodesRParticleBound.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1` ZERO-AXIOM `decide` theorem).
- License: Code/Lean MIT; Notes CC-BY-4.0.
