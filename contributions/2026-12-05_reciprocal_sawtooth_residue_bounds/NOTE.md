# Large-Prime Residue Bounds for Reciprocal Fractional-Part Sums (`arXiv:2611.40438`)

- **Paper:** Ahmadreza Azimifard (Harmonic Research & Technologies), *Large-prime residue bounds for reciprocal fractional-part sums* (`arXiv:2611.40438`).
- **Core Analytic Number-Theoretic Results Formalized:**
  1. **Large-Prime Residue Averaging Formula (`thm:t0`, `thm:t1`):**
     For $Q_N = \prod_{p \in \mathcal{P}_N} p$ with $\mathcal{P}_N = \{p \le N : N < p^2\}$ (so every $n \le N$ has at most one prime factor in $\mathcal{P}_N$) and $C_p(a; N) = \sum_{1 \le m \le \lfloor N/p \rfloor} a_{mp}/m$, averaging $F_N(a; b + k Q_N)$ over $0 \le k < N!$ isolates the unique large-prime shifts:
     $$\mathcal{A}_N(a; b) - \mathcal{A}_N(a; b') = \sum_{p \in \mathcal{P}_N} \frac{(b \bmod p) - (b' \bmod p)}{p} C_p(a; N).$$
     CRT alignment across $p \in \mathcal{P}_N$ achieves $\mathcal{A}_N(a; b_+) - \mathcal{A}_N(a; b_-) = \mathcal{R}_N(a) = \sum_{p \in \mathcal{P}_N} (1 - 1/p) |C_p(a; N)|$ and produces explicit witnesses $u \in \mathbb{N}$ with $|F_N(a; u)| \ge \frac{1}{2} \mathcal{R}_N(a)$.
  2. **Möbius Specialization & Coprime Divisor Sign Cancellation (`thm:t2`, `thm:t3`):**
     For $a_n = \mu(n)$, every $p \in \mathcal{P}_N$ forces $m \le N/p < p \implies p \nmid m \implies \mu(mp) = -\mu(m)$, proving $C_p(\mu; N) = -A_{\lfloor N/p \rfloor}$ (`A_k = sum_{m <= k} mu(m)/m`) and finite witnesses $|F_N(\mu; u)| \ge \frac{1}{2} \sum_{p \in \mathcal{P}_N} (1 - 1/p) |A_{\lfloor N/p \rfloor}|$.
  3. **Explicit PNT Constant Lower Bound (`thm:asymptotic`):**
     Summing prime intervals $(N/(k+1), N/k]$ with exact rational values $A_1=1, A_2=1/2, A_3=A_4=1/6$ establishes $\liminf_{N\to\infty} \frac{\log N}{N} \sup_{u \ge 0} |F_N(\mu; u)| \ge \frac{1}{2} \sum_{k \ge 1} \frac{|A_k|}{k(k+1)} \ge \frac{1}{2} (\frac{1}{2} + \frac{1}{12} + \frac{1}{72} + \frac{1}{120}) = \frac{109}{360}$, ruling out any uniform $O(N^{1-\delta})$ upper bound; note the paper highlights Lean 4.28 formalization (using standard axioms), whereas here we supply a zero-axiom Lean 4.36 constructive kernel alongside exact factorial-averaging checks.
- **Artifacts:**
  - Exact rational CRT/averaging/Möbius verifier: `verify_reciprocal_sawtooth_residue_bounds.py`
  - Zero-axiom Lean 4 formalization: `ReciprocalSawtoothResidueBounds.lean`
