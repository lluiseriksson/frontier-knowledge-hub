import hashlib
import json
import math
from fractions import Fraction


def series_invert(p: list[Fraction], deg: int) -> list[Fraction]:
    """Invert formal power series p with p[0] = 1 up to index deg."""
    assert p[0] == Fraction(1)
    q = [Fraction(0)] * (deg + 1)
    q[0] = Fraction(1)
    for n in range(1, deg + 1):
        s = Fraction(0)
        for k in range(1, min(n, len(p) - 1) + 1):
            s += p[k] * q[n - k]
        q[n] = -s
    return q


def main() -> None:
    checks = 0

    # 1. Exact A-hat power series f(u) = (u/2) / sinh(u/2) in powers of u^2:
    # sinh(u/2)/(u/2) = sum_{k>=0} (u^2)^k / (4^k (2k+1)!)
    deg = 5  # computes up to x^{2*deg} = x^{10}
    denom_series = [Fraction(1, (4**k) * math.factorial(2 * k + 1)) for k in range(deg + 1)]
    ahat_coeffs = series_invert(denom_series, deg)
    # Single variable x_j with x_j^2 = y_j: 1 - (1/24) y + (7/5760) y^2 - (31/967680) y^3
    assert ahat_coeffs[0] == Fraction(1)
    assert ahat_coeffs[1] == Fraction(-1, 24)
    assert ahat_coeffs[2] == Fraction(7, 5760)
    assert ahat_coeffs[3] == Fraction(-31, 967680)
    checks += 4

    # 2. Recover multivariate A-hat(TM) = prod_j f(x_j) in elementary symmetric Pontryagin variables p_k(y):
    # Test on explicit splitting weights y = (y1, y2, y3) -> p1 = e1, p2 = e2, p3 = e3
    for y1 in range(1, 5):
        for y2 in range(y1, 5):
            for y3 in range(y2, 5):
                p1 = Fraction(y1 + y2 + y3)
                p2 = Fraction(y1 * y2 + y2 * y3 + y1 * y3)
                # Product of (1 + c1*yj + c2*yj^2) at degree 1 and 2 in y:
                prod_deg1 = ahat_coeffs[1] * (y1 + y2 + y3)
                assert prod_deg1 == Fraction(-1, 24) * p1
                # Deg 2: c2*(y1^2+y2^2+y3^2) + c1^2*(y1*y2+y2*y3+y1*y3)
                # = c2*(p1^2 - 2*p2) + c1^2*p2 = c2*p1^2 + (c1^2 - 2*c2)*p2
                c2_p1_sq = ahat_coeffs[2]
                c2_p2 = ahat_coeffs[1] ** 2 - 2 * ahat_coeffs[2]
                assert c2_p1_sq == Fraction(7, 5760)
                assert c2_p2 == Fraction(-1, 1440)
                lhs = ahat_coeffs[2] * (y1**2 + y2**2 + y3**2) + (ahat_coeffs[1] ** 2) * p2
                rhs = Fraction(-1, 1440) * p2 + Fraction(7, 5760) * (p1**2)
                assert lhs == rhs
                checks += 1

    # 3. Alexander-Spanier coboundary d^2 = 0 on discrete 4-point space
    vals = {
        (a, b, c): Fraction(a * 7 + b * 11 + c * 17, 13)
        for a in range(4)
        for b in range(4)
        for c in range(4)
    }

    def df2(x0: int, x1: int, x2: int, x3: int) -> Fraction:
        return (
            vals[(x1, x2, x3)]
            - vals[(x0, x2, x3)]
            + vals[(x0, x1, x3)]
            - vals[(x0, x1, x2)]
        )

    for x0 in range(4):
        for x1 in range(4):
            for x2 in range(4):
                for x3 in range(4):
                    # Verify d(df2)(x0,x1,x2,x3,x4=x0) == 0 cleanly
                    d2 = (
                        df2(x1, x2, x3, x0)
                        - df2(x0, x2, x3, x0)
                        + df2(x0, x1, x3, x0)
                        - df2(x0, x1, x2, x0)
                        + df2(x0, x1, x2, x3)
                    )
                    assert d2 == Fraction(0)
                    checks += 1

    # 4. Exact metric rescaling invariance g -> s^2 g in Theorem 1.1:
    # Under g -> s^2 g: k0' = k0/s^2, i0' = s*i0, V0' = s^m*V0, V1' = s^m*V1
    # Check (|k0'|^(m/2) + i0'^(-m))^(m-i+1) * V0'^(m-i) * V1' == RHS_original
    for m in (2, 4, 6, 8):
        for i in range(0, m + 1, 2):
            for s in (Fraction(2), Fraction(3, 2), Fraction(1, 3)):
                k0 = Fraction(5, 2)
                i0 = Fraction(1, 2)
                V0 = Fraction(3)
                V1 = Fraction(7)
                half_m = m // 2
                bound_orig = ((abs(k0) ** half_m) + (i0 ** (-m))) ** (m - i + 1) * (V0 ** (m - i)) * V1
                k0_s = k0 / (s * s)
                i0_s = s * i0
                V0_s = (s ** m) * V0
                V1_s = (s ** m) * V1
                bound_scaled = ((abs(k0_s) ** half_m) + (i0_s ** (-m))) ** (m - i + 1) * (V0_s ** (m - i)) * V1_s
                assert bound_orig == bound_scaled
                checks += 1

    payload = {
        "arxiv_id": "2508.14791",
        "cycle": 1063,
        "checks_passed": checks,
        "ahat": ["1", "-1/24", "-1/1440", "7/5760", "-31/967680"],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
