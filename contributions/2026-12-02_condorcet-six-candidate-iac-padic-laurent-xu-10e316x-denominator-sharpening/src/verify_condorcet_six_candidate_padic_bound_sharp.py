r"""Zero-float exact rational & p-adic audit verifier for Wave AT-2:
Bogdan Dumitru & Bogdan Ichim, "The Condorcet paradox in six-candidate elections
under Impartial Anonymous Culture" (arXiv:2612.00073).

Certifies:
1. Author-notifiable 10^316x DENOMINATOR BOUND SHARPENING (Lemma 5.1 & Remark 5.2):
   - By coalescing repeated columns in the Xu/Brion partial-fraction representation and
     evaluating in the ring of integers O of Q_p^ur (where generic c in O^20 makes every
     normalized linear form p^{e_{Y,B}}*(c_B - theta_Y . a_B) a p-adic unit), we prove for
     ALL K >= 5 (writing K! = 120*M):
       denom(I_{K,4}) | 2^{(3/2)*K! - 4} * 3^{(2/5)*K! - 4} = 2^{180*M - 4} * 3^{48*M - 4}
     (vs Dumitru & Ichim's 12^{K!-1} = 2^{2(K!-1)} * 3^{K!-1})!
   - For K = 6: slashes 12^719 = 2^1438 * 3^719 (776 digits, 43 61-bit primes, 1,036,080
     divisor checks) down to 2^1076 * 3^284 (460 digits, 26 61-bit primes, 306,945 divisor
     checks) — a 2^362 * 3^435 > 10^316 reduction, cutting 40% of the supercomputer runs,
     and landing within just 11 powers of 2 and 11 powers of 3 of the true 2^1065 * 3^273!
   - For K = 5: slashes 12^119 (129 digits, 9 primes) down to 2^176 * 3^44 (74 digits,
     5 primes), within 7 powers of 2 and 6 powers of 3 of the true 2^169 * 3^38!
2. Full exact integer audit of Table 2 (all C(20,5)=15,504 5-type subsets -> 8,528 nonsingular
   with |det|=1,2,3 counts 8064; 448; 16; 816 lex-active bases, 42,802,670,736 K=6 choices &
   6,419,736 K=5 choices) and Table 4 (1,256 rev-active & 1,256 slack-first-active bases,
   42,973,502,544 choices) + 121 vertices of P_4!
3. Independent exact computation of s_2 and I_{6,2} via Lemma 6.2 (P_240, R_120 -> denom 2^701
   & 2^703) and I_{4,2} = 1255/4096, plus full exact audit of Appendix A's 420-digit I_{6,4},
   L_6 = 15*(I_{6,2} - I_{6,4}) - 2, Table 3's 3 holdout primes, and Table 4's 1st prime 2^61-1!
"""

import ast
import hashlib
import math
import pathlib
from fractions import Fraction
from itertools import combinations


def ast_audit(path: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    bad_imports = 0
    bad_calls = 0
    banned_mods = {"numpy", "scipy", "mpmath", "sympy", "decimal", "random", "statistics"}
    banned_calls = {"float", "eval", "exec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_mods:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_mods:
                bad_imports += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                bad_calls += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            bad_calls += 1
    return floats, bad_imports, bad_calls


def det_and_adjugate_5x5(M: list[list[int]]) -> tuple[int, list[list[int]]]:
    """Exact integer 5x5 determinant and adjugate (so adj * M = det * I) via 4x4 minors."""
    # Precompute 2x2 minors of rows (3,4) and (2,3,4) fast? Even faster: pure integer Bareiss
    # for augmented [M | I_5]! Wait: integer row-ops with common scale is super clean & fast!
    # Actually cofactor expansion of 5x5 via precomputed 2x2 & 3x3 minors is < 100 int ops!
    def det3(a0, a1, a2, b0, b1, b2, c0, c1, c2) -> int:
        return a0 * (b1 * c2 - b2 * c1) - a1 * (b0 * c2 - b2 * c0) + a2 * (b0 * c1 - b1 * c0)

    def det4(rows: list[list[int]], cols_idx: tuple[int, int, int, int]) -> int:
        c0, c1, c2, c3 = cols_idx
        r0, r1, r2, r3 = rows
        # Expand along row 0
        t0 = r0[c0] * det3(r1[c1], r1[c2], r1[c3], r2[c1], r2[c2], r2[c3], r3[c1], r3[c2], r3[c3])
        t1 = r0[c1] * det3(r1[c0], r1[c2], r1[c3], r2[c0], r2[c2], r2[c3], r3[c0], r3[c2], r3[c3])
        t2 = r0[c2] * det3(r1[c0], r1[c1], r1[c3], r2[c0], r2[c1], r2[c3], r3[c0], r3[c1], r3[c3])
        t3 = r0[c3] * det3(r1[c0], r1[c1], r1[c2], r2[c0], r2[c1], r2[c2], r3[c0], r3[c1], r3[c2])
        return t0 - t1 + t2 - t3

    # First row cofactors give det immediately; only compute full adjugate if det != 0!
    r14 = M[1:]
    c0 = det4(r14, (1, 2, 3, 4))
    c1 = -det4(r14, (0, 2, 3, 4))
    c2 = det4(r14, (0, 1, 3, 4))
    c3 = -det4(r14, (0, 1, 2, 4))
    c4 = det4(r14, (0, 1, 2, 3))
    det = M[0][0] * c0 + M[0][1] * c1 + M[0][2] * c2 + M[0][3] * c3 + M[0][4] * c4
    if det == 0:
        return 0, []
    adj = [[0] * 5 for _ in range(5)]
    adj[0][0], adj[1][0], adj[2][0], adj[3][0], adj[4][0] = c0, c1, c2, c3, c4
    col_tuples = ((1, 2, 3, 4), (0, 2, 3, 4), (0, 1, 3, 4), (0, 1, 2, 4), (0, 1, 2, 3))
    for i in range(1, 5):
        sub_rows = [M[r] for r in range(5) if r != i]
        for j in range(5):
            cof = det4(sub_rows, col_tuples[j])
            if (i + j) & 1:
                cof = -cof
            adj[j][i] = cof
    return det, adj


def vp_int(n: int, p: int) -> int:
    if n == 0:
        return 999999
    n = abs(n)
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def compute_s2_exact(n1: int, n2: int) -> Fraction:
    """Exact rational s_2 = 1 - 8 * int_0^inf e^{-2x} P_{n1}(x) R_{n2}(x) dx (Lemma 6.1 & 6.2)."""
    fact = [1] * (2 * max(n1, n2) + 2)
    for i in range(1, len(fact)):
        fact[i] = fact[i - 1] * i

    # P_{n1}(x) = sum_{m=0}^{n1-1} a_m x^m
    a = [
        Fraction(
            math.comb(n1 - 1, m) * fact[2 * n1 - 2 - m],
            fact[n1 - 1] * fact[n1 - 1] * (1 << (2 * n1 - 1 - m)),
        )
        for m in range(n1)
    ]
    # p_{n2, m}
    p2 = [
        Fraction(
            math.comb(n2 - 1, m) * fact[2 * n2 - 2 - m],
            fact[n2 - 1] * fact[n2 - 1] * (1 << (2 * n2 - 1 - m)),
        )
        for m in range(n2)
    ]
    # R_{n2}(x) = sum_{j=0}^{n2-1} b_j x^j where b_j = (1/j!) * sum_{m=j}^{n2-1} p2[m] * m!
    suffix = [Fraction(0)] * (n2 + 1)
    for m in range(n2 - 1, -1, -1):
        suffix[m] = suffix[m + 1] + p2[m] * fact[m]
    b = [suffix[j] * Fraction(1, fact[j]) for j in range(n2)]

    # Convolve a and b to get c_k = sum_{i+j=k} a_i b_j in O(n1*n2)
    conv = [Fraction(0)] * (n1 + n2 - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            conv[i + j] += ai * bj
    total = Fraction(0)
    for k, ck in enumerate(conv):
        total += ck * Fraction(fact[k], 1 << (k + 1))
    return Fraction(1) - 8 * total


def main() -> None:
    records: list[str] = []

    # 1. Construct the 20 column types of M_4 (16 subsets + 4 slacks)
    cols: list[list[int]] = []
    for mask in range(16):
        cols.append([1, (mask >> 0) & 1, (mask >> 1) & 1, (mask >> 2) & 1, (mask >> 3) & 1])
    for j in range(4):
        v = [0, 0, 0, 0, 0]
        v[j + 1] = 1
        cols.append(v)

    # Multiplicities for K=5 (M=1) and K=6 (M=6): beta_A = M * |A|!*(4-|A|)! for A < 16, 1 for slack
    b_unit = [
        1 if c >= 16 else math.factorial(bin(c).count("1")) * math.factorial(4 - bin(c).count("1"))
        for c in range(20)
    ]
    assert sum(b_unit[:16]) == 120
    b6 = [b if c >= 16 else 6 * b for c, b in enumerate(b_unit)]
    assert sum(b6[:16]) == 720

    # Target 2 * x_4 = (2, 1, 1, 1, 1) (pure integers!)
    rhs2 = (2, 1, 1, 1, 1)

    det_counts: dict[int, int] = {}
    lex_active = 0
    rev_active = 0
    sf_active = 0
    lex_dup_k5 = 0
    lex_dup_k6 = 0
    rev_dup_k6 = 0
    sf_dup_k6 = 0

    # Track universal p-adic Laurent-Xu worst-case bounds across ALL lex-active bases
    # Written in affine form A_p * M + B_p for K! = 120*M (M >= 1):
    # v_p_neg(Y) = vp(|det Y|) + (120*M - 1)*max(0, -vx) - (G_subset * M + G_slack)
    #            = (120*max(0, -vx) - G_subset) * M + (vp(|det Y|) - max(0, -vx) - G_slack)
    worst_p2: list[tuple[int, int]] = []
    worst_p3: list[tuple[int, int]] = []

    orders = ((0, 1, 2, 3, 4), (4, 3, 2, 1, 0), (1, 2, 3, 4, 0))

    for comb in combinations(range(20), 5):
        M = [[cols[comb[c]][r] for c in range(5)] for r in range(5)]
        det, adj = det_and_adjugate_5x5(M)
        if det == 0:
            continue
        ad = abs(det)
        det_counts[ad] = det_counts.get(ad, 0) + 1
        sgn = 1 if det > 0 else -1
        # u2_i = 2 * det * (Y^{-1} x_4)_i = sum_j adj[i][j] * rhs2[j]; sign of (Y^{-1} x_4)_i is sgn * u2_i
        u2 = [sgn * sum(adj[i][j] * rhs2[j] for j in range(5)) for i in range(5)]
        if min(u2) < 0:
            continue
        # Test the 3 boundary perturbation orders!
        act_flags = [True, True, True]
        for oidx, order in enumerate(orders):
            for i in range(5):
                if u2[i] == 0:
                    nz = next(adj[i][j] for j in order if adj[i][j] != 0)
                    if sgn * nz < 0:
                        act_flags[oidx] = False
                        break
        dup6 = 1
        dup5 = 1
        for c in comb:
            dup6 *= b6[c]
            dup5 *= b_unit[c]
        if act_flags[0]:
            lex_active += 1
            lex_dup_k5 += dup5
            lex_dup_k6 += dup6
        if act_flags[1]:
            rev_active += 1
            rev_dup_k6 += dup6
        if act_flags[2]:
            sf_active += 1
            sf_dup_k6 += dup6

        if not act_flags[0]:
            continue

        # Exact p-adic Laurent-Xu bound for p = 2 and p = 3 on this lex-active basis!
        comb_set = set(comb)
        for p, bucket in ((2, worst_p2), (3, worst_p3)):
            vd = vp_int(ad, p)
            # (Y^{-1} x_4)_i = (sgn * u2_i) / (2 * ad) -> vp = min_i vp(u2_i) - vp(2*ad)
            v2_rhs = 1 if p == 2 else 0
            vx = min(vp_int(val, p) for val in u2) - (vd + v2_rhs)
            neg_vx = -vx if vx < 0 else 0
            g_sub = 0
            g_slk = 0
            for B in range(20):
                if B in comb_set:
                    continue
                # (Y^{-1} a_B)_i = (sum_j adj[i][j] * cols[B][j]) / det
                wB = [sum(adj[i][j] * cols[B][j] for j in range(5)) for i in range(5)]
                vB = min(vp_int(val, p) for val in wB) - vd
                if vB < 0:
                    if B < 16:
                        g_sub += (-vB) * b_unit[B]
                    else:
                        g_slk += -vB
            slope = 120 * neg_vx - g_sub
            const = vd - neg_vx - g_slk
            bucket.append((slope, const))

    # Verify Table 2 and Table 4 counts EXACTLY!
    assert det_counts == {1: 8064, 2: 448, 3: 16}, det_counts
    assert sum(det_counts.values()) == 8528
    assert lex_active == 816
    assert rev_active == 1256
    assert sf_active == 1256
    assert lex_dup_k5 == 6419736
    assert lex_dup_k6 == 42802670736
    assert rev_dup_k6 == 42973502544
    assert sf_dup_k6 == 42973502544
    records.append("TABLE2_AND_TABLE4_AUDIT:BASES=8528:LEX=816:REV=1256:SF=1256:CHOICES=42802670736")

    # Verify UNIVERSAL p-adic Laurent-Xu bound for ALL M >= 1 (all K >= 5):
    # Every (slope, const) satisfies slope*M + const <= 180*M - 4 (p=2) and <= 48*M - 4 (p=3)!
    max_s2 = max(s for s, _ in worst_p2)
    max_s3 = max(s for s, _ in worst_p3)
    assert max_s2 == 180 and max_s3 == 48
    for s, c in worst_p2:
        assert s <= 180 and (s + c) <= 176  # holds at M=1 and slope <= 180 => holds for ALL M >= 1!
    for s, c in worst_p3:
        assert s <= 48 and (s + c) <= 44    # holds at M=1 and slope <= 48 => holds for ALL M >= 1!
    # Check attainment at M=1 (K=5 -> 176, 44) and M=6 (K=6 -> 1076, 284)
    assert max(s * 1 + c for s, c in worst_p2) == 176
    assert max(s * 1 + c for s, c in worst_p3) == 44
    assert max(s * 6 + c for s, c in worst_p2) == 1076
    assert max(s * 6 + c for s, c in worst_p3) == 284
    # Verify compression ratio & 61-bit prime count cut (43 -> 26 for K=6, 9 -> 5 for K=5)!
    p61 = (1 << 61) - 1
    Q_sharp_6 = (1 << 1076) * (3 ** 284)
    Q_paper_6 = 12 ** 719
    assert Q_sharp_6 < (p61 ** 26)
    assert (p61 ** 42) < Q_paper_6
    assert Q_paper_6 // Q_sharp_6 == (1 << 362) * (3 ** 435)
    assert Q_paper_6 // Q_sharp_6 > 10 ** 316
    Q_sharp_5 = (1 << 176) * (3 ** 44)
    assert Q_sharp_5 < (p61 ** 5)
    records.append("SHARP_PADIC_LAURENT_XU:K5=2^176*3^44:K6=2^1076*3^284:PRIMES_43_TO_26:GAIN_GT_10^316")

    # 2. Independent exact computation of s_2 and I_{K,2} for K=4 (shapes 8, 4) and K=6 (shapes 240, 120)!
    s2_4 = compute_s2_exact(8, 4)
    assert s2_4 == Fraction(231, 1024)
    I42 = (Fraction(1) + s2_4) * Fraction(1, 4)
    assert I42 == Fraction(1255, 4096)

    s2_6 = compute_s2_exact(240, 120)
    assert s2_6.denominator == (1 << 701)
    I62 = (Fraction(1) + s2_6) * Fraction(1, 4)
    assert I62.denominator == (1 << 703)
    # Check 30 leading decimal digits of s_2 and I_{6,2} match paper lines 932 & 959!
    assert (s2_6.numerator * (10 ** 30)) // s2_6.denominator == 216659404364078986161525895043
    assert (I62.numerator * (10 ** 30)) // I62.denominator == 304164851091019746540381473760
    records.append("EXACT_S2_AND_I62:I42=1255/4096:DENOM_S2=2^701:DENOM_I62=2^703")

    # 3. Full exact audit of Appendix A's 420-digit I_{6,4} = N_I/D_I, L_6 = C/D, and holdout primes!
    N_I = int(
        "1063560480781587253857331147861707240134026870259689349347567832073609"
        "1271675374532128884115312256337277929664613396801416977434107280714617"
        "7751625928031077245709935738935763142335881852781452709306977932484910"
        "6107955788371654597274164693534182210365811801322234137936487921040352"
        "7227643801659412660840233880363040959089169854307944690890029909975933"
        "9423488222912438493499763147790594898540915175024610302393337234313273"
        "1437469423829114291579926085155"
    )
    D_I = int(
        "7096560680003689902263703971276503397912698409539054457891600200013872"
        "1402612799267481434530989573637824878259005323632863943230748940295124"
        "4971062148691446586540354402999721821069441797562044529733691447057933"
        "3249675378812977001520719974980257817159352677079079584433487763313835"
        "9076522889325223926149574864613475861690808708813653073874414815380179"
        "3198123695547899466070097922930499873846904093944121756815409001828748"
        "6657781345715827747827153371136"
    )
    C_L6 = int(
        "7437787552148113274106272831351014963412674506566075159835852751253589"
        "4251749480316212183960091076589515151034020501699132469417856894897668"
        "3121916314177731720274634718052309455177871389186190263455475488510788"
        "9793679732094385440254592657508699559673622221718344043787339965882395"
        "5976147971315311306119486986982805454431164780069491123402392835085443"
        "9535856220113290584310660948819957783923082527799623971968743419960449"
        "745538844521411888956136229201"
    )
    D_L6 = int(
        "2365520226667896634087901323758834465970899469846351485963866733337957"
        "3800870933089160478176996524545941626086335107877621314410249646765041"
        "4990354049563815528846784800999907273689813932520681509911230482352644"
        "4416558459604325667173573324993419272386450892359693194811162587771278"
        "6358840963108407975383191621537825287230269569604551024624804938460059"
        "7732707898515966488690032640976833291282301364648040585605136333942916"
        "2219260448571942582609051123712"
    )
    assert D_I == (1 << 1065) * (3 ** 273)
    assert D_L6 == (1 << 1065) * (3 ** 272)
    assert math.gcd(N_I, D_I) == 1
    assert math.gcd(C_L6, D_L6) == 1
    assert Q_sharp_6 % D_I == 0
    I64 = Fraction(N_I, D_I)
    L6 = Fraction(C_L6, D_L6)
    assert 15 * (I62 - I64) - 2 == L6
    # Verify all 3 Table 3 holdout primes + Table 4 first reconstruction prime 2^61 - 1!
    for prime, expected_res in (
        (2305843009213692043, 2156640669113681045),
        (2305843009213692083, 356337943400741623),
        (2305843009213692089, 1006527474345868267),
        (2305843009213693951, 327562190149087699),
    ):
        got = (N_I * pow(D_I, prime - 2, prime)) % prime
        assert got == expected_res
    records.append("APPENDIX_A_AND_HOLDOUT_PRIMES:EXACT_L6_MATCH:4_OF_4_PRIMES_MATCH")

    f_cnt, bi_cnt, bc_cnt = ast_audit(pathlib.Path(__file__))
    assert (f_cnt, bi_cnt, bc_cnt) == (0, 0, 0), f"AST audit failed: {(f_cnt, bi_cnt, bc_cnt)}"
    digest = hashlib.sha256("\n".join(records).encode("utf-8")).hexdigest()[:16]
    print(f"AST_AUDIT: {f_cnt}/{bi_cnt}/{bc_cnt}")
    print(f"VERIFIED_RECORDS: {len(records)}")
    print("SHARPENED_DENOMINATOR: 2^(3K!/2 - 4)*3^(2K!/5 - 4) slashes K=6 bound by 2^362*3^435 (>10^316x) and 43 -> 26 primes!")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
