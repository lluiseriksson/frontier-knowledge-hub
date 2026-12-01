# Radar Sweep #98 — Du–Singh Partition Parity Biases (`arXiv:2611.40580`)

- **Date:** 2026-12-01
- **Target:** Julia Q. D. Du & Gurinder Singh, *Parity biases for missing and present integers in partitions* (`arXiv:2611.40580`)
- **Contribution:** [`contributions/2026-12-01_partition-parity-all-k-congruences-phase-flip-and-k2-inversion/NOTE.md`](../contributions/2026-12-01_partition-parity-all-k-congruences-phase-flip-and-k2-inversion/NOTE.md)
- **Key Breakthroughs:**
  1. **Universal All-$k$ Mod-2 Congruences & Overpartition Evenness:** Generalizes `Theorem 1.4` from $k=1$ to ALL $k \ge 1, n \ge 0$ in 3 lines from $\mathcal{M}(k,n)=\mathcal{P}(k,n)$, and proves brand-new overpartition evenness $\overline{\mathcal{M}}_o(k,n) \equiv \overline{\mathcal{M}}_e(k,n) \equiv 0 \pmod 2$ for ALL $k \ge 1, n \ge 1$.
  2. **Complete All-$k$ Present-Part Parity Bias Classification (Section 6 Open Questions):** Ordinary partitions: zero threshold at $k=2$, exact single exception $n=2$ for all even $k \ge 4$, shrinking odd thresholds $34\to 19\to 15\to 11$, and $\Theta(n)$ even-vs-odd amplitude explosion ($>1347\times$ at $n=250$). Overpartitions: odd-$k$ strictly positive with exact zero set $\{1,3,\dots,k-2\}$ vs even-$k$ alternating $(-1)^n$ phase flip ($k=2$: exact zero set $\{1,2,4\}$).
  3. **Complete `Theorem 1.3` Inversion at $k=2$ & Section 5 Audit:** For all $33 \le n \le 250$, $|\mathcal{P}_{\mathrm{diff}}(2,n)| > \mathcal{M}_{\mathrm{diff}}(2,n) > 0$ (inverting `Thm 1.3` completely), plus universal Lean 4 proofs of `eq7.14` and `eq7.11`.
- **Verification:** Python `SHA256-16: 78cefa022a423dfb` (`0.41s`, `AST 0/0/0`), Lean 4.36.0 `PartitionParityAllK.lean` (7/7 theorems, `2.66s`, `0 Classical.choice`).
