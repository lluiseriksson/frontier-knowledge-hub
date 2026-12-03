# Sweep #2417 — arXiv:2611.39499: Symmetric Algebra Free Resolutions of Deviation-Three Ideals, Tail Identity & 3 Errata

- **Source:** Neeraj Kumar & Aniruddha Saha, *Free resolutions of symmetric algebras of a class of ideals of deviation three*, `arXiv:2611.39499` (`math.AC`).
- **Contribution:** `contributions/2026-12-03_dev3_sym_resolutions/` (Contrib `#2348`, `OPP-2026-12-03-2440`, `LEM-2026-12-03-333315613`).
- **Key Findings Beyond Paper:**
  1. **Universal Double-Complex Tail Rank Identity:** $\sum_{i=0}^{n-5} (-1)^i (i+1)\binom{n}{5+i} = \binom{n-2}{3}$ (verified $n=5..30$, confirming $\operatorname{Sym}(\langle J,h \rangle)$ Euler char $= 0$ via $\operatorname{rank}(Z_2)=10$).
  2. **First Concrete Polynomial Realizations (Paper Had Zero Examples):** Direct $\mathbb{F}_{31}$ Koszul homology on $\langle (x,y)^4, z \rangle$ gives `H_0=[1,2,3,4]`, `H_3=[4,3,2,1]` (degs `15..18`), `H_totals=[10,30,30,10,0,0,0]`, exact Lemma 2.1 over 15 degrees + strictly-nested Class I colon chain $(x^3,y^2) \subsetneq (x^2,y^2) \subsetneq (x,y^2)$.
  3. **3 Rigor Errata Caught:** Lines 775 & 799 inject phantom $K_2/K_3$ at $\ell=0,1$ (Euler shift $+5 \ne 0$ for $n=6$); line 945 confuses free resolution of $A/\langle J,h \rangle$ with Koszul complex; line 209 typo (`\nu_3`, `B`).
- **Verification:** Python `ALL PASS` (`286 ms`, SHA-256 `a581401e377a2d9a...`) + Lean 4.36.0 `20/20` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `9` axiom-free).
