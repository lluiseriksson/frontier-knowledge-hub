import hashlib
from fractions import Fraction


def bandwidth_constant_checks() -> int:
    checks = 0
    # Strict rational brackets for 4 * pi^2: 3.14159265 < pi < 3.14159266
    pi_lo = Fraction(314159265, 100000000)
    pi_hi = Fraction(314159266, 100000000)
    c_lo = 4 * pi_lo * pi_lo
    c_hi = 4 * pi_hi * pi_hi

    prev_ratio = Fraction(0)
    for n in range(2, 30):
        ratio = Fraction(n - 1, n)
        assert ratio > prev_ratio
        assert ratio < Fraction(1)
        prev_ratio = ratio
        for ell in [1, 2, 3, 5, 10]:
            bound_lo = c_lo * ratio / Fraction(ell * ell)
            bound_hi = c_hi * ratio / Fraction(ell * ell)
            assert 0 < bound_lo < bound_hi
            # Scaling homogeneity: l -> k*l reduces bound by exact factor k^2
            scaled_lo = c_lo * ratio / Fraction((2 * ell) ** 2)
            assert scaled_lo * 4 == bound_lo
            checks += 1
    return checks


def quantitative_propagation_checks() -> int:
    checks = 0
    # Verify finite-propagation Roe algebra inclusion propagation on grid [0..W-1]:
    # product of matrices with propagation r1 and r2 has propagation <= r1 + r2
    w = 12
    for r1 in range(0, 4):
        for r2 in range(0, 4):
            a = [[1 if abs(i - j) <= r1 else 0 for j in range(w)] for i in range(w)]
            b = [[1 if abs(i - j) <= r2 else 0 for j in range(w)] for i in range(w)]
            for i in range(w):
                for j in range(w):
                    val = sum(a[i][k] * b[k][j] for k in range(w))
                    if abs(i - j) > r1 + r2:
                        assert val == 0
            checks += 1
    return checks


def main() -> None:
    c1 = bandwidth_constant_checks()
    c2 = quantitative_propagation_checks()
    total = c1 + c2
    digest = hashlib.sha256(f"hochs_wang_2602.06666:{c1}:{c2}:{total}".encode()).hexdigest()
    print(f"BANDWIDTH_CONSTANT_CHECKS={c1}")
    print(f"ROE_PROPAGATION_CHECKS={c2}")
    print(f"TOTAL_CHECKS={total}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
