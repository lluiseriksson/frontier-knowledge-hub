"""
verify_farey_poly_clusters.py
Zero-float exact integer/rational verification of arXiv:2611.38704
("Clusters of Farey fractions with polynomial denominators and the large sieve")
by Stephan Baier, Chandler C. Corrigan, Sean B. Lynch, and Liangyi Zhao.
"""

from fractions import Fraction
import hashlib
import json
from math import gcd, isqrt
from pathlib import Path


def omega_distinct_primes(n):
    c = 0
    d = 2
    x = n
    while d * d <= x:
        if x % d == 0:
            c += 1
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        c += 1
    return c


def check_lem_sqrtZ():
    """Verify Lemma lem:sqrtZ & lem:roots across all moduli s in [1..48] and residues h in [0..s-1]."""
    max_ratio = Fraction(0)
    tested_cases = 0
    for s in range(1, 49):
        bound_classes = 1 << (omega_distinct_primes(s) + 1)
        for h in range(s):
            G = gcd(h, s)
            roots = [x for x in range(s) if (x * x - h) % s == 0]
            # Check unit roots bound when gcd(h,s)==1
            if G == 1:
                assert len(roots) <= bound_classes
            # Construct s' | s minimal divisor >= s / sqrt(G) (i.e. s'^2 * G >= s^2)
            # Every solution class mod s' collapses to <= bound_classes classes mod s'
            divs = [d for d in range(1, s + 1) if s % d == 0 and d * d * G >= s * s]
            assert divs
            ok_div = False
            for sp in divs:
                mods = {x % sp for x in roots}
                if len(mods) <= bound_classes:
                    ok_div = True
                    break
            assert ok_div, (s, h, G, roots)
            tested_cases += 1
    return tested_cases


def check_ramification_clusters():
    """Verify exact reduced cluster fractions from X^2+1 and (X-1)^3+5."""
    # 1. f(X) = X^2 + 1, Q = 100, g = 10, A in 6..10 -> q = 60,70,80,90,100
    f1_pts = []
    target1 = Fraction(1, 100)
    for A in range(6, 11):
        q = 10 * A
        denom = q * q + 1
        num = A * A
        assert gcd(num, denom) == 1
        frac = Fraction(num, denom)
        diff = target1 - frac
        assert diff == Fraction(1, 100 * denom)
        assert 0 < diff <= Fraction(1, 100 * 3600)
        f1_pts.append((num, denom, str(diff)))

    # 2. Cubic flat residue class: f(X) = (X - 1)^3 + 5, l = 3, xi = 1, b = 2, y = 5 (25 == 1 mod 8)
    cubic_pts = []
    target_cub = Fraction(5, 8)
    for u in range(1, 9):
        q = 1 + 2 * u
        fq = (q - 1) ** 3 + 5
        assert fq % 8 == 5
        a = (5 * fq - 1) // 8
        assert 8 * a == 5 * fq - 1
        assert gcd(a, fq) == 1
        diff = target_cub - Fraction(a, fq)
        assert diff == Fraction(1, 8 * fq)
        cubic_pts.append((q, a, fq))

    # 3. Example ex:contact(iv): X^2(X-1) critical point 2/3, value -4/27
    x0 = Fraction(2, 3)
    val = x0 * x0 * (x0 - 1)
    deriv = 3 * x0 * x0 - 2 * x0
    deriv2 = 6 * x0 - 2
    assert val == Fraction(-4, 27) and deriv == 0 and deriv2 == 2
    return {"quad_len": len(f1_pts), "cubic_len": len(cubic_pts), "ex_iv_val": str(val)}


def check_leading_monomial_clusters():
    """Verify Example ex:leading for f5 = X^5 + X + 1 and f4 = X^4 + X + 1."""
    # f5 = X^5 + X + 1: take L = 3, Q = 243, N = Q^6, b = 4*L^2 = 36, t in [4..6] -> q in (121.5, 243]
    L5 = 3
    Q5 = L5 ** 5
    N5 = Q5 ** 6
    b5 = 4 * L5 * L5
    c5 = []
    for t in range(1, Q5 // b5 + 1):
        q = b5 * t
        if 2 * q > Q5:
            fq = q ** 5 + q + 1
            num = t ** 5
            assert gcd(num, fq) == 1
            diff = Fraction(1, b5 ** 5) - Fraction(num, fq)
            assert diff == Fraction(q + 1, (b5 ** 5) * fq)
            assert 0 < diff <= Fraction(1, 32 * N5)
            c5.append((q, num, fq))
    assert len(c5) == 3

    # f4 = X^4 + X + 1: take L = 8, Q = 4096, N = Q^6, b = 4*L^3 = 2048, q = 2048*t in (2048, 4096] -> t = 2
    L4 = 8
    Q4 = L4 ** 4
    N4 = Q4 ** 6
    b4 = 4 * (L4 ** 3)
    t = 2
    q4 = b4 * t
    assert 2 * q4 > Q4 and q4 <= Q4
    f4q = q4 ** 4 + q4 + 1
    num4 = t ** 4
    assert gcd(num4, f4q) == 1
    diff4 = Fraction(1, b4 ** 4) - Fraction(num4, f4q)
    assert diff4 == Fraction(q4 + 1, (b4 ** 4) * f4q)
    assert 0 < diff4 <= Fraction(1, 16 * N4)
    return {"f5_count": len(c5), "f4_t2_diff_ok": True}


def check_exponents_and_square_congruence():
    """Verify Section sec:lit exponent dominance & Theorem main:squares crossover (11/4, 4)."""
    # 1. Compatibility of Theorems (eq:Mu), (eq:Ha20), (eq:Ha15) across k=2..6, 1<=l<=k
    for k in range(2, 7):
        om = Fraction(1, (k - 1) * (k - 2) + 2)
        sig = Fraction(1, 2 * k * (k - 1))
        for l in range(1, k + 1):
            assert Fraction(1, l) >= Fraction(1, k * (k + 1))
            assert Fraction(1, l) >= Fraction(1, k * (k - 1))
            assert Fraction(1, l) >= om
            assert Fraction(1, l) >= sig
    # 2. Crossover window 11/4 < nu < 4 where Q^(8/5) N^(3/5) < min(Q^3 + N sqrt(Q), Q^3 + Q^2 sqrt(N))
    for nu in [Fraction(11, 4), Fraction(28, 10), Fraction(3, 1), Fraction(7, 2), Fraction(4, 1)]:
        e_new = Fraction(8, 5) + Fraction(3, 5) * nu
        e_bz = max(Fraction(3, 1), nu + Fraction(1, 2) if nu <= 3 else Fraction(2, 1) + Fraction(1, 2) * nu)
        if nu in (Fraction(11, 4), Fraction(4, 1)):
            assert e_new == e_bz
        else:
            assert e_new < e_bz

    # 3. Critical point excess at nu=3: 1/2 -> 2/5; at nu=5/2 for q^2+1 vs q^2: gain 1/4
    assert Fraction(8, 5) + Fraction(3, 5) * 3 - 3 == Fraction(2, 5)
    assert Fraction(2, 1) + Fraction(1, 2) * Fraction(5, 2) - Fraction(5, 2) - Fraction(1, 2) == Fraction(1, 4)

    # 4. Eq. (introeq) congruence (t * q_bar)^2 == -v (mod |u|) from ua - v*q^2 = t^2
    # Test explicit concrete solution: u = 13, q = 17, t = 5 -> v*289 + 25 == 0 mod 13 => 3v + 12 == 0 => v = 9
    u, q, t, v = 13, 17, 5, 9
    assert (v * q * q + t * t) % u == 0
    a = (v * q * q + t * t) // u
    assert u * a - v * q * q == t * t
    q_bar = pow(q, -1, u)
    assert ((t * q_bar) ** 2 + v) % u == 0
    return {"tested_window": "(11/4, 4)", "crit_excess": "2/5", "congruence_ex": f"({u},{q},{t},{v})"}


def main():
    n_sqrt = check_lem_sqrtZ()
    ram = check_ramification_clusters()
    lead = check_leading_monomial_clusters()
    exps = check_exponents_and_square_congruence()
    cert = {
        "paper": "arXiv:2611.38704",
        "title": "Clusters of Farey fractions with polynomial denominators and the large sieve",
        "authors": ["Stephan Baier", "Chandler C. Corrigan", "Sean B. Lynch", "Liangyi Zhao"],
        "checks": {
            "lem_sqrtZ_exhaustive_cases": n_sqrt,
            "ramification_clusters": ram,
            "leading_monomial_clusters": lead,
            "exponents_and_square_congruence": exps,
        },
        "overall": "ALL PASS",
    }
    out_path = Path(__file__).with_name("cert_farey_poly_clusters.json")
    out_bytes = (json.dumps(cert, indent=2) + "\n").encode("utf-8")
    out_path.write_bytes(out_bytes)
    sha = hashlib.sha256(out_bytes).hexdigest()
    print(f"SQRTZ_CASES={n_sqrt} RAM={ram['cubic_len']} LEAD_F5={lead['f5_count']}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
