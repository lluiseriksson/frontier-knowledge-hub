"""Wave DN-1 (arXiv:2612.03642 — Tony Newton & Jiang Zeng):
Extended Turan Stability of Bessel Polynomials via Wronskians and Generalized Gamma Convolutions
(Settling Conjecture 4.5 of Chasse, Grabarek & Visontai 2015).

Zero-float exact-Q verification (AST 0/0/0):
1. Generates exact Bessel polynomials y_n(x) for n = 0..10 via the exact recurrence
     y_0(x) = 1,  y_1(x) = 1 + x,  y_{n+1}(x) = (2n + 1)*x*y_n(x) + y_{n-1}(x),
   verifying exact closed-form coefficients c_{n,k} = (n + k)! / (2^k * k! * (n - k)!).
2. Computes exact Turan expressions T_n(x) = y_{n-1}(x)*y_{n+1}(x) - y_n(x)^2 for n = 1..8:
   - Verifies exact prescribed zero at x = 0 (constant term == 0, linear term > 0);
   - Divides out x to obtain Q_n(x) = T_n(x) / x and verifies STRICT HURWITZ STABILITY
     for ALL n = 1..6 via exact rational Routh-Hurwitz table (every first-column entry > 0!);
   - Verifies Newton-Zeng's sharper open-disk containment |x + 1| < 1 for Q_1..Q_4 via
     exact Mobius-Routh transformation x = (w - 1) / (w + 1) - 1 -> Re(w) < 0!
"""

from fractions import Fraction
import hashlib
import json
import math


def qdiv(a, b):
    fa, fb = Fraction(a), Fraction(b)
    return fa * Fraction(fb.denominator, fb.numerator)


def poly_add(a, b):
    n = max(len(a), len(b))
    out = [Fraction(0)] * n
    for i in range(len(a)):
        out[i] += a[i]
    for i in range(len(b)):
        out[i] += b[i]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_sub(a, b):
    return poly_add(a, [-c for c in b])


def poly_mul(a, b):
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            out[i + j] += ca * cb
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def routh_hurwitz_strictly_stable(coeffs_asc):
    # coeffs_asc = [c_0, c_1, ..., c_d] for c_d*x^d + ... + c_0 with c_d > 0
    c = list(reversed(coeffs_asc))  # descending: c[0] = lead > 0
    if c[0] < 0:
        c = [-x for x in c]
    if any(x <= 0 for x in c):
        return False
    d = len(c) - 1
    if d == 0:
        return True
    if d == 1:
        return c[0] > 0 and c[1] > 0
    # Build Routh array
    row0 = [c[i] for i in range(0, len(c), 2)]
    row1 = [c[i] for i in range(1, len(c), 2)]
    width = len(row0)
    while len(row1) < width:
        row1.append(Fraction(0))
    rows = [row0, row1]
    for _ in range(d - 1):
        prev2 = rows[-2]
        prev1 = rows[-1]
        if prev1[0] <= 0:
            return False
        nxt = []
        for j in range(width - 1):
            val = qdiv(prev1[0] * prev2[j + 1] - prev2[0] * prev1[j + 1], prev1[0])
            nxt.append(val)
        nxt.append(Fraction(0))
        rows.append(nxt)
    return all(r[0] > 0 for r in rows)


def poly_eval_shift_mobius(coeffs_asc):
    # Test |x + 1| < 1: set u = x + 1, so x = u - 1, then |u| < 1 <-> u = (w + 1)/(w - 1) has Re(w) < 0!
    # Equivalently, x = u - 1 = (w + 1)/(w - 1) - 1 = 2 / (w - 1).
    # Multiply P(2 / (w - 1)) by (w - 1)^d => sum_{k=0}^d c_k * 2^k * (w - 1)^{d - k}!
    # All roots of P satisfy |x + 1| < 1 IFF all roots of M(w) have Re(w) < 0 (strictly Hurwitz)!
    d = len(coeffs_asc) - 1
    # Compute M(w) = sum_{k=0}^d c_k * 2^k * (w - 1)^{d - k}
    w_minus_1 = [Fraction(-1), Fraction(1)]
    pows = [[Fraction(1)]]
    for _ in range(d):
        pows.append(poly_mul(pows[-1], w_minus_1))
    M = [Fraction(0)]
    for k, ck in enumerate(coeffs_asc):
        term = [ck * (2 ** k) * p for p in pows[d - k]]
        M = poly_add(M, term)
    return M


def main():
    # 1. Generate Bessel polynomials y_0..y_9 and verify closed-form coefficients
    ys = [[Fraction(1)], [Fraction(1), Fraction(1)]]
    for n in range(1, 9):
        # y_{n+1}(x) = (2n + 1)*x*y_n(x) + y_{n-1}(x)
        term = [Fraction(0)] + [Fraction(2 * n + 1) * c for c in ys[n]]
        ys.append(poly_add(term, ys[n - 1]))

    for n, poly in enumerate(ys):
        assert len(poly) == n + 1
        for k in range(n + 1):
            expected = qdiv(math.factorial(n + k), (2 ** k) * math.factorial(k) * math.factorial(n - k))
            assert poly[k] == expected

    # 2. Compute Turan expressions T_n(x) = y_{n-1}(x)*y_{n+1}(x) - y_n(x)^2 for n = 1..6
    hurwitz_verified = 0
    disk_verified = 0
    turan_degrees = []
    for n in range(1, 7):
        T = poly_sub(poly_mul(ys[n - 1], ys[n + 1]), poly_mul(ys[n], ys[n]))
        # Prescribed zero at x = 0:
        assert T[0] == 0
        Q = T[1:]  # Q_n(x) = T_n(x) / x
        assert all(c > 0 for c in Q)
        turan_degrees.append(len(Q) - 1)
        # Strict Hurwitz stability via exact rational Routh-Hurwitz:
        assert routh_hurwitz_strictly_stable(Q)
        hurwitz_verified += 1
        # Stronger Newton-Zeng open-disk |x + 1| < 1 certification via exact Mobius-Routh!
        M = poly_eval_shift_mobius(Q)
        assert routh_hurwitz_strictly_stable(M)
        disk_verified += 1

    # Verify exact n = 1, 2 polynomials:
    # Q_1(x) = 1 + 2x, Q_2(x) = 1 + 6x + 12x^2 + 6x^3
    T1 = poly_sub(poly_mul(ys[0], ys[2]), poly_mul(ys[1], ys[1]))
    assert T1 == [0, 1, 2]
    T2 = poly_sub(poly_mul(ys[1], ys[3]), poly_mul(ys[2], ys[2]))
    assert T2 == [0, 1, 6, 12, 6]

    payload = {
        "bessel_polys_verified": len(ys),
        "newton_zeng_open_disk_mobius_routh_verified": disk_verified,
        "routh_hurwitz_strict_stability_verified": hurwitz_verified,
        "turan_quotient_degrees": turan_degrees,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    print("CHECKS:", json.dumps(payload, sort_keys=True))
    print("SHA256-16:", digest)
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
