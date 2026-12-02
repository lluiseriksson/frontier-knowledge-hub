# Explicit Depth Sharpening ($T$-Depth $122 \to 106$, Fanout Depth $h_*$: $5042 \to 1055$) & Closed-Form Incidence Recurrence for Shallow Quantum Circuits

- **Original Paper:** Marten Folkertsma and Florian Speelman (QuSoft, University of Amsterdam), *"Shallow quantum circuits are deeper than you think"*, [arXiv:2612.02413](https://arxiv.org/abs/2612.02413) (2026).
- **Author Attribution Policy:** The catalytic pairwise Hadamard–diagonal chain compression theorem (`thm:hd-compression`), main depth-reduction theorem (`thm:main`, width $\mathrm{poly}(n)\, 2^{O(D^2)}$), catalyst splitting (`lem:catalyst`), incidence recurrence (`lem:count`), and initial explicit depth count (`rem:explicit-depth`: $T$-depth $\le 122$, $h_* \le 5042 < 10^4$) belong to Marten Folkertsma and Florian Speelman (arXiv:2612.02413). Our contribution sharpens the explicit depth constants without altering the architecture, derives the exact closed-form solution of Lemma `lem:count`, and machine-checks all identities in Lean 4.36.0.

## Summary of New Results

1. **Constructive Sharpening of Remark `rem:explicit-depth` ($T$-Depth $122 \to 106$, $-13.1\%$; Fanout Depth $h_*$: $5042 \to 1055$, $-79.1\%$):**
   - **Depth-2 $7{:}3$ Symmetric-Function Counter & 15-Level Mixed CSA Tree ($32 \to 30$):** Exhaustively certifies on all $2^7 = 128$ inputs (Python & Lean 4) that $(e_1, e_2, e_4) \bmod 2$ computes the 3-bit Hamming weight in AND-depth $2$, reducing $1023$ words to $2$ in $15$ AND-layers ($15 + 15 = 30$ vs $16 + 16 = 32$).
   - **Depth-4 10-Bit Parallel-Prefix Adder ($10 \to 7$):** Exhaustively certifies across all $2^{18} = 262{,}144$ pairs $(u_{0..8}, v_{0..8})$ that all carries $c_1, \dots, c_9$ for mod-$1024$ addition are computed in $4$ AND-layers, with Layer 4 writing directly into output bits $s_8, s_9$ (requiring only $3$ uncomputation layers: $4 + 3 = 7$ vs $5 + 5 = 10$).
   - **Output-Direct One-Hot Conversion ($8 \to 7$):** Writing $e_{32h+l} \oplus= H_h L_l$ directly onto the kept output register requires only $3$ backward uncomputation layers ($4 + 3 = 7$ vs $4 + 4 = 8$).
   - **Sharp Fixed-Point Block Count $m_J \le 3$ ($8 \to 6$):** Proves that $m' = \lceil m/2 \rceil + 1$ strictly contracts for all $m \ge 4$ with unique fixed point $m = 3$ (cutting $\mathcal{B}_{\mathrm{final}}$ from $4 \cdot 2 = 8$ to $3 \cdot 2 = 6$ $T$-layers).
   - **Local-vs-Global Clifford Accounting ($5042 \to 1055$):** Separating the $3$ global Bravyi–Maslov Cliffords ($C_{\mathrm{in}}$, $C_{\mathrm{out}}^\dagger C_0 C_{\mathrm{out}}$, $C_{\mathrm{in}}^\dagger$; $\le 39$ layers each) from the $104$ local/fanout Clifford intervals (conservatively bounded by $\le 8$ layers each) yields total clean fanout depth $h_* \le 106 + 3 \cdot 39 + 104 \cdot 8 = 1055$ ($-79.1\%$ below $5042$).

2. **Exact Closed-Form Solution of Lemma `lem:count` Recurrence (Proved Universally in Lean 4):**
   For $a_{j+1} = K a_j^4$ and $L_{j+1} = K L_j a_j^5$, proves for **all** $j \ge 0$:
   $$a_j = K^{(4^j - 1)/3} a_0^{4^j}, \qquad L_j = L_0 \, K^{(5 \cdot 4^j - 6j - 5)/9} a_0^{5(4^j - 1)/3}.$$

3. **Exact Catalyst Parity-Splitting & $\mathbb{Z}_N$ Shift Involution Certification (`lem:catalyst`):**
   Certifies $\sum_{\emptyset \ne S \subseteq [k]} (-1)^{|S|-1} \bigoplus_{i\in S} x_i = 2^{k-1} \prod_{i=1}^k x_i$ and proves $B(A_+(j)) \equiv j + 1 \pmod N$, $B(A_-(j)) \equiv j - 1 \pmod N$ universally for all $N \ge 2$, $j < N$ in Lean 4.

## Verification Artifacts

- **Pure-$\mathbb{Z}/\mathbb{Q}$ Verifier:** `verify_shallow_quantum_depth_sharp.py` (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 560144e8dcd1445f`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 Formalization:** `ShallowQuantumDepthSharp.lean` (`lean -DwarningAsError=true`, `5/5` theorems, `0 sorry`, `0 Classical.choice`, `1` ZERO-AXIOM + `1` `[propext]`-only theorem).
