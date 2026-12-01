# Radar Sweep #104 — Erdős Problem #1052: Unconditional One-Leaf-Root Diophantine Classifications & Hargrave Theorem F (`doi:10.5281/zenodo.24713536`)

- **Date:** 2026-12-01
- **Target:** Mason Hargrave, *Unitary perfect numbers with nearly squarefree odd part: Lean-verified results (Erdős Problem 1052)* (`doi:10.5281/zenodo.24713536`, Snapshot v5, 1 Dec 2026)
- **Contribution:** [`contributions/2026-12-01_erdos1052-unconditional-one-leaf-diophantine-and-theorem-f-lean/NOTE.md`](../contributions/2026-12-01_erdos1052-unconditional-one-leaf-diophantine-and-theorem-f-lean/NOTE.md)
- **Key Breakthroughs:**
  1. **Elementary All-Odd Catalan Slice (Eliminating §6 Mihăilescu Citation):** Proves in zero-Mathlib Lean 4 that for EVERY odd integer $z \ge 3$, $a \ge 1$, $v \ge 2$: $2^a + 1 = z^v \iff (a, z, v) = (3, 3, 2)$.
  2. **Unconditional Resolution of Hargrave's Unproved §6 One-Leaf-Root Equation ($2^a+1, \Pi=\{3\}$):** Replaces Hargrave's $a < 600$ search (`STATEMENT.md` §6, `reduction/PROOFS.txt:67`) with a complete all-$a$ proof: $2^a+1 = 3^v y \land y+1 = 2^b 3^c$ ($y \ge 5$ prime) $\iff a \in \{2, 4, 5\}$.
  3. **Unconditional Twin `TZ(3)`, `TZ(5)`, $\Pi=\{5\}$ & Universal Even-Exponent No-Go:** Proves $3^e+5=2^k \implies (e,k)\in\{(1,3),(3,5)\}$ (via $\bmod\,64 \to \bmod\,17$), $5^e+3=2^k \implies (e,k)\in\{(1,3),(3,7)\}$ (via $\bmod\,256 \to \bmod\,641$), $2^a+1=5^v y$ ($y\ge 7$ prime: ZERO solutions), and universal all-odd $z\ge 5$, even $e\ge 2$ one-leaf no-go.
  4. **First Zero-`Classical.choice` Lean 4 Verification of Hargrave's Unrefereed `[paper]` `Theorem F / Corollary F1` ($i_p \le 1, j_q \le 1$) & `R2 Mass Gap 477`** + full integrity audit of Hargrave's 41 Lean files (`0 sorry / 0 axiom / 0 native_decide`).
- **Verification:** Python `SHA256-16: e8ebc488a78d6fe5` (`0.30s`, `AST 0/0/0`), Lean 4.36.0 `Erdos1052OneLeafDiophantine.lean` (10/10 theorems, `9.01s`, `0 Classical.choice`).
