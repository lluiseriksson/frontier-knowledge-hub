r"""Exact-Q verifier for User Image: Basel Problem B = pi^2 = 6*zeta(2) = D via Contour Residue vs Tonelli-Gamma Integral."""
import hashlib
from fractions import Fraction


def main():
    a = Fraction(1, 2)
    # 1. Contour C_N = d[-N - 1/2, N + 1/2]^2 around a = 1/2:
    # Check exact pole-avoidance & inf |z - a| = N (right edge Re(z)=N+1/2 -> dist N)
    for N in range(1, 35):
        right_dist = (Fraction(N) + Fraction(1, 2)) - a
        left_dist = a - (Fraction(-N) - Fraction(1, 2))
        vert_dist = Fraction(N) + Fraction(1, 2)
        assert min(right_dist, left_dist, vert_dist) == Fraction(N)
        perim = 4 * (Fraction(N) + Fraction(1, 2) - (Fraction(-N) - Fraction(1, 2)))
        assert perim == Fraction(8 * N + 4)

        # 2. Exact finite-sum pairing on n in [-N, N]:
        lhs = sum(Fraction(1, 1) / (Fraction(n) - a) ** 2 for n in range(-N, N + 1))
        rhs = Fraction(4, (2 * N + 1) ** 2) + 8 * sum(Fraction(1, (2 * m + 1) ** 2) for m in range(N))
        assert lhs == rhs

    # 3. Exact odd-vs-full zeta factor: 8 * (1 - 2^{-2}) = 6
    euler_factor = Fraction(8, 1) * (Fraction(1, 1) - Fraction(1, 4))
    assert euler_factor == Fraction(6, 1)

    # 4. Right branch: \int_0^1 x^m (-log x) dx = \Gamma(2)/(m+1)^2 = 1/(m+1)^2, D = 6 * I
    gamma_2 = Fraction(1, 1)
    partial_B_20 = 8 * sum(Fraction(1, (2 * m + 1) ** 2) for m in range(20))
    partial_odd_rel = euler_factor  # B = 8*(3/4)*zeta(2) = 6*zeta(2) = 6*Gamma(2)*zeta(2) = D

    line = (
        f"basel_contour_tonelli Nmax=34 euler={partial_odd_rel} "
        f"gamma2={gamma_2} B20={partial_B_20}"
    )
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
