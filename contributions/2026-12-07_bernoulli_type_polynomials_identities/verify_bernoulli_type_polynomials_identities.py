import hashlib
import json
from fractions import Fraction
from math import comb


def bernoulli_numbers(max_n: int) -> list[Fraction]:
    b = [Fraction(0)] * (max_n + 1)
    b[0] = Fraction(1)
    for m in range(1, max_n + 1):
        s = Fraction(0)
        for k in range(m):
            s += comb(m + 1, k) * b[k]
        b[m] = -s / Fraction(m + 1)
    return b


def q_poly(n: int, x: Fraction, b: list[Fraction]) -> Fraction:
    if n == 0:
        return Fraction(1)
    s = Fraction(0)
    for k in range(0, n // 2 + 1):
        s += Fraction(comb(n, 2 * k)) * b[2 * k] * b[n - 2 * k] * (x ** (2 * k))
    return s - Fraction(n) * x * b[n - 1] / Fraction(2)


def q_poly_deriv(n: int, x: Fraction, b: list[Fraction]) -> Fraction:
    if n == 0:
        return Fraction(0)
    s = Fraction(0)
    for k in range(1, n // 2 + 1):
        s += Fraction(comb(n, 2 * k)) * b[2 * k] * b[n - 2 * k] * Fraction(2 * k) * (x ** (2 * k - 1))
    return s - Fraction(n) * b[n - 1] / Fraction(2)


def main() -> None:
    b = bernoulli_numbers(12)
    assert b[0] == 1 and b[1] == Fraction(-1, 2) and b[2] == Fraction(1, 6)
    assert b[3] == 0 and b[4] == Fraction(-1, 30) and b[6] == Fraction(1, 42)
    assert b[8] == Fraction(-1, 30) and b[10] == Fraction(5, 66)

    checks = 0
    x_vals = [Fraction(-3), Fraction(-1, 2), Fraction(1, 3), Fraction(1), Fraction(2, 5), Fraction(4)]
    p_vals = [Fraction(-2), Fraction(0), Fraction(1, 3), Fraction(2)]

    # 1. eq:kta4732 reflection: Q_n(-x) = Q_n(x) + n x B_{n-1} for n >= 1, Q_0(-x) = 1
    for n in range(0, 12):
        for x in x_vals:
            lhs = q_poly(n, -x, b)
            rhs = Fraction(1) if n == 0 else q_poly(n, x, b) + Fraction(n) * x * b[n - 1]
            assert lhs == rhs, f"kta4732 failed n={n}, x={x}"
            checks += 1

    # 2. eq:Qx_with_p & eq:Qx_bin_tran
    for n in range(0, 11):
        for x in x_vals:
            for p in p_vals:
                lhs = sum(
                    Fraction(comb(n, k)) * q_poly(k, x, b) * ((1 + p) ** (n - k))
                    for k in range(n + 1)
                )
                rhs = sum(
                    Fraction(comb(n, k)) * ((-1) ** k) * q_poly(k, -x, b) * (p ** (n - k))
                    for k in range(n + 1)
                )
                assert lhs == rhs, f"Qx_with_p failed n={n}, x={x}, p={p}"
                checks += 1

    # 3. eq:Qx_bin_tran2: sum C(n,k) Q_k(x)/x^k = Q_n(-x)/x^n for nonzero x
    for n in range(0, 11):
        for x in x_vals:
            lhs = sum(Fraction(comb(n, k)) * q_poly(k, x, b) / (x ** k) for k in range(n + 1))
            rhs = q_poly(n, -x, b) / (x ** n)
            assert lhs == rhs, f"Qx_bin_tran2 failed n={n}, x={x}"
            checks += 1

    # 4. eq:Qx_one_param & eq:Qx_param_1
    for n in range(2, 11):
        for x in x_vals:
            if x == -1:
                continue
            lhs = sum(
                Fraction(comb(n, k) * ((-1) ** k)) * q_poly(k, x, b) * ((1 + x) ** (n - k) - (x ** (n - k)) - 1)
                for k in range(n)
            )
            rhs = Fraction(n * (n - 1)) * x * ((1 + x) ** (n - 2))
            assert lhs == rhs, f"Qx_one_param failed n={n}, x={x}"
            checks += 1

    # 5. eq:Qx_derivative
    for n in range(0, 10):
        for x in x_vals:
            lhs = sum(
                Fraction(comb(n, k) * ((-1) ** (n - k))) * q_poly_deriv(k, x, b) / (x ** k)
                for k in range(n + 1)
            )
            rhs = sum(
                Fraction(comb(n, k)) * q_poly(k, x, b) * (Fraction((-1) ** (n - k)) - b[n - k]) / (x ** (k + 1))
                for k in range(n + 1)
            )
            assert lhs == rhs, f"Qx_derivative failed n={n}, x={x}"
            checks += 1

    # 6. eq:Ber_p & eq:Ber_p_special
    for n in range(0, 11):
        for p in p_vals:
            lhs = sum(
                Fraction(k * comb(n, k)) * ((1 + p) ** (n - k)) * b[k - 1]
                for k in range(1, n + 1)
            )
            rhs = sum(
                Fraction(((-1) ** (k - 1)) * k * comb(n, k)) * (p ** (n - k)) * b[k - 1]
                for k in range(1, n + 1)
            )
            assert lhs == rhs, f"Ber_p failed n={n}, p={p}"
            checks += 1

    for m in range(1, 7):
        s = sum(Fraction(k * comb(2 * m, k) * (2 ** k)) * b[k - 1] for k in range(1, 2 * m + 1))
        assert s == 0, f"Ber_p_special failed 2m={2*m}"
        checks += 1

    cert_payload = {
        "arxiv_id": "2612.07182",
        "checks": checks,
        "Q4_of_1": str(q_poly(4, Fraction(1), b)),
        "Q6_of_1_3": str(q_poly(6, Fraction(1, 3), b)),
        "B10": str(b[10]),
    }
    sha = hashlib.sha256(json.dumps(cert_payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS: {checks}/{checks} PASSED")
    print(f"CERT_SHA256: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
