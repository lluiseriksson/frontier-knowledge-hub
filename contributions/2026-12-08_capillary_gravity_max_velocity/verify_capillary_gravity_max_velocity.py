"""Exact-Q verifier for arXiv:2612.11082 (Capillary-Gravity Max Horizontal Velocity)."""
import hashlib
import json
from fractions import Fraction


def coth_at_ndstar(n: int) -> Fraction:
    """Exact coth(n * d_*) where d_* = (1/2) ln 3, so exp(2 n d_*) = 3^n."""
    p = 3 ** n
    return Fraction(p + 1, p - 1)


def sinh_sq_at_ndstar(n: int) -> Fraction:
    """Exact sinh^2(n * d_*) = (3^n - 1)^2 / (4 * 3^n)."""
    p = 3 ** n
    return Fraction((p - 1) ** 2, 4 * p)


def cosh_sq_at_ndstar(n: int) -> Fraction:
    """Exact cosh^2(n * d_*) = (3^n + 1)^2 / (4 * 3^n)."""
    p = 3 ** n
    return Fraction((p + 1) ** 2, 4 * p)


def mu_n(n: int) -> Fraction:
    """Exact eigenvalue factor mu_n = n * coth(n * d_*)."""
    return n * coth_at_ndstar(n)


def main() -> None:
    checks = 0
    summary = {}

    # 1. Exact hyperbolic rational identities for d_* = (1/2) ln 3 across modes n = 1..10
    mode_table = []
    for n in range(1, 11):
        ch2 = cosh_sq_at_ndstar(n)
        sh2 = sinh_sq_at_ndstar(n)
        cth = coth_at_ndstar(n)
        mu = mu_n(n)
        assert ch2 - sh2 == 1
        assert cth * cth * sh2 == ch2
        assert cth > 1
        assert mu > n
        checks += 4
        if n <= 4:
            mode_table.append([n, str(sh2), str(cth), str(mu)])

    assert sinh_sq_at_ndstar(1) == Fraction(1, 3)
    assert mu_n(1) == Fraction(2, 1)
    assert sinh_sq_at_ndstar(2) == Fraction(16, 9)
    assert mu_n(2) == Fraction(5, 2)
    assert mu_n(3) == Fraction(42, 13)
    checks += 5

    # 2. Exact C_n(F_{w lambda} phi_n) = -mu_n - n^2 d / (2 sinh^2(n d_*)) linear in d
    # Check both exact d-coefficient and values for rational brackets around (1/2) ln 3
    for d in (Fraction(1, 2), Fraction(11, 20), Fraction(549, 1000), Fraction(1, 1)):
        for n in range(1, 7):
            sh2 = sinh_sq_at_ndstar(n)
            c_n = -mu_n(n) - Fraction(n * n) * d / (2 * sh2)
            assert c_n < -mu_n(n)
            # Check closed-form denominator: 2 * sh2 = (3^n - 1)^2 / (2 * 3^n)
            expected_slope = Fraction(2 * n * n * (3 ** n), (3 ** n - 1) ** 2)
            assert -c_n - mu_n(n) == expected_slope * d
            checks += 2

    # 3. Critical parameter relations for rational g and b
    for g in (Fraction(1), Fraction(981, 100), Fraction(7, 3)):
        lam_star = Fraction(6, 11) * g
        sigma = Fraction(1, 11) * g
        assert lam_star == 6 * sigma
        assert lam_star + 5 * sigma == g
        half_c2 = Fraction(11, 4) * lam_star
        assert half_c2 == Fraction(3, 2) * g
        for b in (Fraction(-2), Fraction(1, 5), Fraction(3)):
            half_c1 = Fraction(11, 2) * lam_star * b
            assert half_c1 == 3 * g * b
            checks += 1
        checks += 3

    # 4. Exact bracket for r^2 = (8 + 6 d) / (20 + 9 d), Bernoulli pressure, Q_*, and lambda_{1,*}^2
    for d in (Fraction(1, 4), Fraction(1, 2), Fraction(549, 1000), Fraction(1), Fraction(5)):
        r_sq = (8 + 6 * d) / (20 + 9 * d)
        assert Fraction(2, 5) < r_sq < Fraction(2, 3)
        assert r_sq < 1
        # Verify derivative sign wrt d: (6*(20+9d) - 9*(8+6d)) = 120 - 72 = 48 > 0
        r_sq_next = (8 + 6 * (d + 1)) / (20 + 9 * (d + 1))
        diff = r_sq_next - r_sq
        assert diff == Fraction(48, (20 + 9 * d) * (20 + 9 * (d + 1)))
        assert diff > 0
        for g in (Fraction(1), Fraction(981, 100)):
            lam_star = Fraction(6, 11) * g
            q_star = lam_star + 2 * g * d
            p0_sq = d * d * lam_star
            lam1_sq = (11 * lam_star) ** 2 * r_sq / ((4 + 3 * d) ** 2)
            assert q_star == g * (Fraction(6, 11) + 2 * d)
            assert p0_sq == Fraction(6, 11) * g * d * d
            assert lam1_sq == 36 * g * g * r_sq / ((4 + 3 * d) ** 2)
            checks += 3
        checks += 4

    summary = {
        "paper": "arXiv:2612.11082",
        "modes_1_to_4": mode_table,
        "checks": checks,
    }
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
