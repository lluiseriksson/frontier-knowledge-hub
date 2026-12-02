# User Batch A-2: Independent Audit, Uniform-Parity Corollary, Anchored Reduction, and Mod-4 Sharpness for Best & Wanless Conjecture 3.15 (`Best-and-Wanless-s-Conjecture-3.15-Proof`)

- **Original Work:** Trevor Bissonette (`github.com/Bissonette-Data-Solutions-Corp/Best-and-Wanless-s-Conjecture-3.15-Proof`, *A four-corner congruence for near-transversals of Latin squares*, Lean 4 + Mathlib proof), proving Conjecture 3.15 of Darcy Best and Ian M. Wanless, *Parity of transversals of Latin squares*, *Algebraic Combinatorics* **3** (2020), 539–557 (`DOI:10.5802/alco.103`).
- **Attribution & Provenance:** The complete general-$n$ proof of Conjecture 3.15 ($4 \mid t_{ac} + t_{bc} + t_{ad} + t_{bd}$ for every Latin square $L$ of order $n$) and the `BestWanless315.lean` formalization belong strictly to Trevor Bissonette (resolving Best & Wanless Conjecture 3.15). Our independent static integrity audit, uniform-parity and anchored-$(n-1)^2$ reduction theorems, and zero-axiom modulus-4 sharpness witnesses (failing $\bmod\,8$ even for distinct rows and columns!) below are our independent verified contributions.

## Executive Summary of Independent Audit & New Verified Results

1. **Static Integrity Audit of `BestWanless315.lean` (1,623 lines):**
   - Verified `0 sorry`, `0 custom axioms`, `0 native_decide`, and exact faithful mathematical definitions of `IsLatin` (row & column injectivity on `Fin n`), `near` (exact partial transversal count omitting row $r$ and column $c$), and `conjecture_3_15` (all `a, b, c, d : Fin n`, including repeated indices).

2. **Uniform-Parity Corollary & Anchored $(n-1)^2$ Reduction (Theorems 1–2):**
   - Setting $a = b$ (and $c = d$) in Conjecture 3.15 immediately gives $2(t_{ac} + t_{ad}) \equiv 0 \pmod 4 \iff t_{ac} \equiv t_{ad} \pmod 2$, proving **all $n^2$ near-transversal counts $t_{rc}$ of any Latin square have the exact same parity**!
   - Furthermore, full `FourCorners` over all $n^4$ quadruples is constructively equivalent to the $(n-1)^2$ anchored congruences $t_{rc} + t_{00} + t_{r0} + t_{0c} \equiv 0 \pmod 4$ together with uniform parity.

3. **Strict Sharpness of Modulus 4 — Fails $\bmod\,8$ Even for Distinct Rows & Columns (Theorems 3–4):**
   - Independently computed exact near-transversal matrices on $Z_1, Z_2, Z_3, Z_4, V_4, Z_5$, and Bissonette's non-group order-5 square `exampleFive` (exact row 0 counts `[1, 7, 3, 3, 3]`).
   - Certified in the Lean 4 kernel (**ZERO-AXIOM**) that $Z_3$ at distinct $(0, 1, 0, 1)$ gives $1 + 1 + 1 + 1 = 4 \equiv 4 \pmod 8$, and `exampleFive` at distinct $(0, 1, 2, 3)$ also gives $\equiv 4 \pmod 8$, proving modulus `4` in Conjecture 3.15 is **strictly sharp** and cannot be strengthened to `8`!

## Verification Artifacts

- Pure-stdlib zero-float verifier: `verify_best_wanless_315_audit_and_sharpness.py` (`AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`).
- Zero-dependency Lean 4.36.0 formalization: `BestWanless315AuditAndSharpness.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` ZERO-AXIOM kernel certificates).
