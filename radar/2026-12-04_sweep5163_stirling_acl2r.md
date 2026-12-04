# Sweep #5163 — Mechanical Proof of Stirling's Approximation in ACL2(r) (6,000-Theorem Milestone) (`arXiv:2612.05731`, Cycle #352)

- **Date:** 2026-12-04
- **Paper:** *A Mechanical Proof of Stirling's Approximation in ACL2(r)*, `arXiv:2612.05731` (`cs.LO`)
- **Contribution:** [#5017 — `contributions/2026-12-04_stirling_acl2r/NOTE.md`](../contributions/2026-12-04_stirling_acl2r/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5188` | **Lemma ID:** `LEM-2026-12-04-333315712`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float Fraction & 10^36 outward interval verifier covering trapezoidal remainder E_step(i), Euler-Maclaurin Basel bounds, factorial-as-stirling-term n=2..25, Wallis product double-factorials, and ACL2(r) lemma-17 convergence to sqrt(2*pi) (SHA-256 `2db7ed3b19df98c53f8dbe472c288b4c6706a30e196e2f29354d3e7c347e0ea0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- **Trapezoidal Remainder & Basel Bounds (`Sec 2–3`)**: Verified the exact integrand identity $\frac{1}{2}(x-(i+\frac{1}{2}))^2-\frac{1}{8} = \frac{1}{2}(x-i)(x-i-1)\le 0$ (`45` checks), FTC antiderivative derivative $F_i'(x)$, exact $E_{\mathrm{step}}(i) = \sum_{k\ge 1}\frac{1}{(2k+1)(2i+1)^{2k}} \in (\frac{1}{12(i+1)^2}, \frac{1}{12i^2})$ for $n=2..25$, and `ln-trapezoid-approximation-error-gross-bounds` $< 1/6$ via constructive finite Basel inductive invariant `S_n <= 2 - 1/n`.
- **Exact Exponential Relation & `n=10` Envelope (`factorial-as-stirling-term-lemma`)**: Checked exact $n! = n^n e^{-n} \sqrt{n}\exp(1 - E(1, n))$ via `10^{36}` outward rational interval powering for all $n=2..25$, and verified $(10! / (\sqrt{20\pi}(10/e)^{10}))^2 \in (1, 1 + 1/59)$.
- **Wallis Product, Double Factorials & `lemma-17` (`Sec 4–5`)**: Proved inductively $4^n(n!)^2$, $(2n-1)!!(2n+1)!!$, $2^n n!(2n-1)!!=(2n)!$, finite Wallis squeeze $\frac{2n}{2n+1}\frac{\pi}{2} < P_n < \frac{\pi}{2}$ (`n=1..30` against pure-`Fraction` Machin $\pi$), and `lemma-17` ($S(20)^2$ within $0.5\%$ of $2\pi$). Flagged minor TeX subscript typo at `stirling.tex` line 519 (`i-1` vs `i=1`).
