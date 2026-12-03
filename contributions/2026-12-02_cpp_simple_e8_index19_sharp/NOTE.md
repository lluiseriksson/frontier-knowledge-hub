# Universal 5th-Power Exclusion, $6.67\times$ $E_8$ Characteristic Upgrade ($s < 2000$), and Index-19 Modular Sharpness for Finite Simple $C_{pp}$-Groups (`arXiv:2612.00065`)

- **Target paper:** Wujie Shi and Yong Yang, *"Finite Simple $C_{pp}$-Groups for Arbitrary Primes"* (`arXiv:2612.00065`, Nov 2026).
- **Exact Python verifier:** [`verify_cpp_simple_e8_index19_sharp.py`](src/verify_cpp_simple_e8_index19_sharp.py) — pure stdlib, zero floats (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `52bebe29f32a5764a6c60633778004071805506938854869e8667839cfe447c1`).
- **Lean 4.36.0 formalization:** [`CppSimpleE8Index19Sharp.lean`](lean/CppSimpleE8Index19Sharp.lean) — **20/20 theorems** (using a zero-axiom univariate polynomial reflection engine `evalP`/`polyNorm`), zero imports, `-DwarningAsError=true`, `LEAN_EXIT=0` (`6.79s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`**.

---

## Executive Summary of Four Sharp Upgrades

### 1. Universal Case-Free 5th-Power Exclusion for All Three $E_8$ Factors ($\Phi_{15}(z^5), \Phi_{20}(z^5), \Phi_{30}(z^5)$)
Shi & Yang's Lemma 8.3 (`lem:phi1530cube`) showed that neither $\Phi_{15}(z^3)$ nor $\Phi_{30}(z^3)$ is a cube (requiring a finite check on $2 \le z \le 7$), but left the $t = 5$ companion untouched. We establish **two completely case-free consecutive-power integer sandwiches** valid for **every integer $z \ge 2$**:

- **All $t \ge 4$ on $\Phi_{20}(z^t)$ (in particular $t = 5$):**
  $$(z^8 - 1)^t < \Phi_{20}(z^t) < (z^8)^t \qquad (\forall z \ge 2,\; \forall t \ge 4).$$
- **Both $\Phi_{15}(z^5)$ and $\Phi_{30}(z^5)$ simultaneously ($\varepsilon \in \{+1, -1\}$, $B(z) = 5z^8 - \varepsilon z^3$):**
  $$(B(z) - 1)^5 < 3125\,\Phi_{15}(\varepsilon z^5) < B(z)^5 \qquad (\forall z \ge 2),$$
  governed by the universal degree-40 polynomial identity (formally reflected over $\mathbb{Z}$ in Lean 4.36.0):
  $$(5z^8 - \varepsilon z^3)^5 - 3125\,\Phi_{15}(\varepsilon z^5) = 1250z^{30} - 3375\varepsilon z^{25} + 3150z^{20} - 3126\varepsilon z^{15} + 3125\varepsilon z^5 - 3125.$$

**Structural Corollary for Theorem 1.1(h),(i):** Whenever $5 \mid a$ in $\Phi_n(s^f) = p^a$ ($n \in \{15, 20, 30\}$), we must have **$5 \nmid f$**, immediately pruning the multiplier `5` from the field-degree orbit $D$ across all three $E_8$ equations (`f = 2^i` for $n=20$, `f = 3^j` for $n=15$, `f = 2^i 3^j` for $n=30$).

### 2. $6.67\times$ Characteristic Upgrade of Corollary 8.4 (`cor:e8smallchar`): From $s < 300$ to $s < 2000$ ($s \ge 2017$)
Shi & Yang excluded proper prime powers $\Phi_n(s^f) = p^a$ ($n \in \{15, 20, 30\}$, $a > 1$) only for defining characteristic $s < 300$ (`13` admissible pairs $(s, t)$ with $t^2 \mid s - 1$, `39` certificates).

Combining Lemma 8.3 ($3 \nmid f$ at $t=3$) with our universal 5th-power exclusion ($5 \nmid f$ at $t=5$), we explicitly certify **all `72 / 72` admissible pairs $(s, t)$ with $s < 2000$** across all three $E_8$ factors (**`216 / 216` empty modular residue sets**), pushing the minimum possible characteristic of any proper-power $E_8$ solution from `300` to **`s >= 2017`** (`2017 - 1 = 9 · 224`). Sixteen concrete post-300 certificates (`s = 307, 379, 397, 401, 433, 487`) are independently verified directly inside the Lean 4.36.0 kernel.

### 3. Modular Sharpness, New $x^{19}$-Invariant Congruences, & $|x| \le 10^6$ Exhaustion for Index-19 ($\Phi_{19}(x) = 19 Y^2$)
For the two remaining index-19 fixed-index equations (Proposition 9.6, `prop:normalized19residue`):
- **Sharpness of `1064 = 8 · 7 · 19`:** Exhaustive verification across all primes $\ell < 1000$ ($\ell \ne 19$) proves $\ell = 7$ is the **unique** prime below `1,000` with $\le 2$ allowed residues (the singleton `{1}`).
- **Two new $x^{19}$-invariant congruences (10.6× extra density pruning on the prime base $s$):**
  - `mod 37`: exactly `11/37` residues `{1, 5, 6, 13, 15, 17, 20, 22, 24, 31, 32}` are allowed, and the set is closed under $x \mapsto x^{19} \pmod{37}$, so it descends unconditionally from $x = \pm q$ to $u = \pm s$ for all $j \ge 0$;
  - `mod 41`: exactly `13/41` residues `{1, 3, 12, 13, 14, 17, 19, 22, 24, 27, 28, 29, 38}` are allowed, likewise closed under $x \mapsto x^{19} \pmod{41}$ (joint surviving density `143 / 1517 < 9.43%`).
- **Exact `mod 23` non-invariance obstruction:** Although `mod 23` admits only `7/23` residues `{1, 3, 7, 8, 10, 15, 20}` for $x = \pm q$, **every non-`1` residue escapes under $x \mapsto x^{19} \pmod{23}$** (e.g. $3^{19} \equiv 6 \notin r_{23}$), so `mod 23` does *not* automatically descend to $u = \pm s$.
- **Exact zero-float search up to $|x| \le 10^6$:** Exhaustive exact `isqrt` check over all `260` residue-admissible integers $1 < |x| \le 10^6$ finds **0 solutions**, forcing $q > 10^6$ (hence $p > 2.29 \times 10^{53}$).

### 4. Universal Algebraic Audit of All Three Elliptic Curves & Extended Giant Pell Prime Pairs
- All three birational elliptic-curve identities (`1296.k1` for $E_6/{}^2E_6$, `200.d2` for $r=5$, `784.c1` for $r=7$), the Large Ree consecutive-square sandwich, and the $\Phi_{15}$ square/cube defect polynomials are formally proved universally over $\mathbb{Z}$ in Lean 4.36.0 (`0 Classical.choice`).
- Extended exact verification of the parametrized Pell $C_{pp}$-branches certifies `(7,5), (41,29), (63018038201, 44560482149)` for $q^2 - 2p^2 = -1$ and exhibits **two new giant prime-pair solutions** beyond Shi–Yang's three examples for $\Phi_3(q)/3 = p^2$ and $\Phi_6(q)/3 = p^2$:
  $$\frac{\Phi_3(2{,}288{,}805{,}793)}{3} = 1{,}321{,}442{,}641^2 \quad (m=8), \qquad \frac{\Phi_6(31{,}878{,}952{,}247)}{3} = 18{,}405{,}321{,}661^2 \quad (m=9).$$
