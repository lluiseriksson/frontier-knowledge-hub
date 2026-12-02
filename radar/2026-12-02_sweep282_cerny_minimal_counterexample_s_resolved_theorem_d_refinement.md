# Sweep #282 — Minimal Counterexamples to the Černý Conjecture: $s$-Resolved Refinement of Theorem D (`arXiv:2612.02285`)

- **Date (UTC):** 2026-12-02T08:56:01Z
- **Original authors:** Emanuele Rodaro & Riccardo Venturi ([arXiv:2612.02285](https://arxiv.org/abs/2612.02285))
- **Contribution:** `contributions/2026-12-02_cerny-minimal-counterexample-s-resolved-theorem-d-1-18-refinement-and-audits` (#261)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 27104e07bf6409f7`; Lean 4.36.0 `6/6`, `0 Classical.choice`, `1` axiom-free):**
  - **Author-notifiable $s$-resolved refinement of Theorem D:** exact SOS certificates prove the fibre budget drops **`2.25x`** from $1/8$ ($s=2$, non-recursive) to $1/18$ for $s=3$, $1/32$ for $s=4$, and $\le 1/(6(s-1))\le 1/18$ for all $s\ge 4$, with a critical phase transition at $s=5$ (tie $1/50$, interior overtaking for all $s\ge 6$); hence the entire $1/8$ barrier arises solely from 2-class monoliths and $c_{\mathrm{no\text{-}2\text{-}monolith}}\le\max\{c_{\mathcal{E}_2}, 1/12\}$.
  - Universal Lean proofs of mass-transfer convexity, weighted mediant existence (`cor:simple-former-rank-sharp`), Theorem C denominators (`12`, `80`), vertical-suffix identity, and envelope induction (`H1–H3`), plus exact finite-state audits of `ex:radical-nontrivial-core`, `ex:fixed-point-C2`, and `ex:balanced-cuts`.
