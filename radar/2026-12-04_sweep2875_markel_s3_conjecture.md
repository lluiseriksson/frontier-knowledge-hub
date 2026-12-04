# Sweep #2875 — Convex Multi-Cycle Logarithmic Moment Theorem Eliminating 78.5% of `prop:prime17` & Independent Zero-Float Audit of Markel's $S_3$ Conjecture (`arXiv:2612.05453`)

- **Date:** 2026-12-04
- **Paper:** Marco Damele, *A proof of Markel's $S_3$ conjecture* (Kourovka Notebook Problem 16.3), `arXiv:2612.05453` (`math.GR`)
- **Contribution:** [#2800 — `contributions/2026-12-04_markel_s3_conjecture/NOTE.md`](../contributions/2026-12-04_markel_s3_conjecture/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2898` | **Lemma ID:** `LEM-2026-12-04-333315631`
- **Verification:** Pure-stdlib zero-float exact-`Fraction` interval verifier `OVERALL: ALL PASS` (`310 ms`, SHA-256 `1fd3c90d9e0f616ca6b0938d5ceb4497904880727d0e03fe0d9e71dcd9632159`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `8` axiom-free).

## Key Advances
1. **NEW Convex Multi-Cycle Logarithmic Moment Theorem (Eliminating `292 / 372 = 78.5%` of `prop:prime17`!):** Proves $\mathbb{E}[(\log |C_Q(Y)|)^s] \ge \frac{3}{2} M_1(s) + \frac{1}{2}\sum_{r=1}^{s-1} \binom{s}{r} M_1(r) M_1(s-r)$ for $N \cong A_n^h$ ($h \ge 2$) via $\binom{k}{2} \ge k - 1$ and $\mathbb{E}[K] \ge 3/2$. Certified via 100% zero-float rational interval arithmetic to exclude ALL SIX primes $p \in \{29\ (s=5), 31\ (s=6), 37\ (s=4), 41\ (s=4), 43\ (s=4), 47\ (s=4)\}$ (plus doubling the margin at $p=53$: `>2.25` vs `1.08`), shrinking `prop:prime17` from `[17, 47]` (`372` pairs) down to just `{17, 19, 23}` (`80` pairs).
2. **Independent Zero-Float Audit & Sharpness Proof:** Independently certifies that all `12` thresholds $M_p$ ($7 \le p \le 47$) in Lemma `lem:smallcentralizer` are **exact sharp minimal** $M_p^*$, audits the Bertrand condition $n/2 < r \le n-4$ ($17 \le p \le 131$), reproduces the exact `372`-pair table, exhaustively verifies Section `sec:s8example` ($251/384 > 65/108$), Lemma `lem:cycles` (`748` partitions, $n=7..16$), and Lemma `lem:analyticmoments` ($p \ge 10^4$).
