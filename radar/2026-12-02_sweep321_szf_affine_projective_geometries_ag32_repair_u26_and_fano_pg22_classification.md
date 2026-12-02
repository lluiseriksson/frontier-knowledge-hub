# Sweep #321 — Skew Zero Forcing Over Affine & Projective Geometries: Lemma 4.3 (AG(3,2)) & 4.5 Repairs, Self-Contained Campbell-Na-Pfeil U_{2,q} Proof & Complete PG(n,q) Classification (Fano PG(2,2) Polarity Graph) (`arXiv:2612.01917`)

- **Date (UTC):** 2026-12-02T13:36:18Z
- **Original author(s):** Dennis Hall, Carter V Oxford, Simon Pfeil & Jesse Taylor ([arXiv:2612.01917](https://arxiv.org/abs/2612.01917))
- **Contribution:** `contributions/2026-12-02_szf-affine-projective-geometries-ag32-repair-u26-proof-and-fano-pg22-classification` (#302)
- **Verification:** Python `0/0/0` (`4d9205f53d484f27`), Lean 4.36.0 `7/7` (`0 Classical.choice`, `2` axiom-free + `1` `[propext]`-only)
- **Key verified results:**
  - **Lemma 4.3 ($AG(3,2)$) & Lemma 4.5 Universal Repairs (Lean 4):** shows the paper's dropped $2^{n-2}$ factor in Lemma 4.3 gives $7 \le 8$ at $n=3$ (failing to rule out $AG(3,2)$), proves the true count $2^{n-2}(2^n-1)(2^{n-1}-1)/3 > 2^n$ (`14 > 8`) for all $n\ge 3$, and replaces Lemma 4.5's hyperplane induction with the universal line excess $q^{n-1}(q^n-1)/(q-1) > q^n$.
  - **First Self-Contained Proof of Unpublished Campbell–Na–Pfeil ($U_{2,q}$ Realizable $\iff q \le 6$):** explicit 6-vertex loopy graph for $U_{2,6}$ verified across all $2^6=64$ subsets in Lean 4, exact $STS(7)$ closure obstruction ruling out $U_{2,7}$, and universal Sch"onheim bound $C(q,3,2) > q$ for all $q \ge 8$.
  - **Complete Classification of SZF-Realizable Projective Geometries $PG(n,q)$ (Resolving Authors' Open Question):** proves $PG(n,q)$ ($n\ge 1$) is SZF-realizable **iff $(n,q)\in\{(1,2),(1,3),(1,4),(1,5),(2,2)\}$**, constructing the Fano plane $PG(2,2)=F_7$ via its $\mathbb{F}_2^3$ dot-product polarity graph (exhaustively verified over all $2^7=128$ subsets in Python & Lean 4!).
