# Linear Saturation for Rota's Basis Conjecture (`arXiv:2612.11180`)

- **Paper:** *Linear saturation for Rota's basis conjecture in every rank, and two copies in almost every even rank* — Eren Ercan (`math.CO`, `math.NT`).
- **Core results verified:**
  1. **Cyclic linear saturation (`Theorem A`):** For all $k \ge \lceil n/2 \rceil$, indexing $kn$ inputs/outputs modulo $kn$ with colour $s \bmod n$ and placing basis $s$ into $\{s, s+1, \dots, s+n-1\} \pmod{kn}$ ensures every output $t$ receives $\{t-n+1, \dots, t\} \pmod{kn}$, representing all $n$ colours.
  2. **Online winding packing & ordinary defect (`Theorem C`, `Table 1`):** For $m \ge n \ge 2$ on a cycle, at most $\lfloor (n-1)^2 / 4 \rfloor$ labels are omitted while $m-n+2$ inputs occur in full. With largest prime $P \le n+1$ and $s = n+1-P$, $n$ transversal bases cover $\ge n^2 - (n-1)s$ labels using each at most twice.
  3. **Signed Latin-square / Alon-Tarsi & divisibility bounds:** Explicit Alon-Tarsi counts $\mathrm{AT}(2)=2$, $\mathrm{AT}(4)=24$, and signed degree-$r$ bipartite graph prime-power divisibility $\prod_p p^{\lfloor r/(2p-1) \rfloor}$, plus exact $\lceil n/2 \rceil$-multiplicity rational/integer matrix verification in low ranks.
- **Artifacts:**
  - Exact zero-float verifier: [verify_rota_linear_saturation_rank.py](./verify_rota_linear_saturation_rank.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [RotaLinearSaturationRank.lean](./lean/RotaLinearSaturationRank.lean)
