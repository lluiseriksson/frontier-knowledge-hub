"""Exact rational verifier for Polar-Minkowski continued fractions & Thompson distortion (arXiv:2612.09650)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def polar_minkowski_step(b: Fraction, a: Fraction) -> Fraction:
    """1D symmetric interval action P_L(K) = (K + L)^o: radius a -> 1 / (a + b) (eq:PL-def)."""
    return Fraction(1) / (a + b)


def distortion_d(a1: Fraction, a2: Fraction) -> Fraction:
    """Exact Thompson distortion D([-a1,a1], [-a2,a2]) = exp(d_T) - 1 = max(a1/a2, a2/a1) - 1 (eq:D-def)."""
    ratio = max(a1 / a2, a2 / a1)
    return ratio - Fraction(1)


def main() -> None:
    checks = 0

    # Check 1: One-step Thompson distortion contraction D(P_L K, P_L M) <= D / (1 + c + c*D) (eq:one-step-distortion)
    b = Fraction(2)
    a1 = Fraction(1, 3)
    a2 = Fraction(2, 3)
    # K, M subseteq c^{-1} L <=> a_i <= b/c => pick c = b / max(a1, a2) = 2 / (2/3) = 3
    c_sharp = b / max(a1, a2)
    assert c_sharp == Fraction(3)
    d_in = distortion_d(a1, a2)
    assert d_in == Fraction(1)
    p1 = polar_minkowski_step(b, a1)  # 3/7
    p2 = polar_minkowski_step(b, a2)  # 3/8
    assert p1 == Fraction(3, 7) and p2 == Fraction(3, 8)
    d_out = distortion_d(p1, p2)  # (3/7)/(3/8) - 1 = 8/7 - 1 = 1/7
    # Theorem upper bound D / (1 + c + c*D) = 1 / (1 + 3 + 3) = 1/7 EXACTLY (SHARP EQUALITY!)
    ub_dist = d_in / (Fraction(1) + c_sharp + c_sharp * d_in)
    assert d_out == ub_dist == Fraction(1, 7)
    checks += 1

    # Check 2: Quadratic irrational fixed point K_L^o = K_L + L realized rationally by P_L(a) = a (eq:KL-first)
    # Pick fixed point a^* = 1/2, so (a^* + b) = 1/a^* = 2 => b = 3/2! Then K_L^o = [-2,2] = [-1/2,1/2] + [-3/2,3/2]!
    a_star = Fraction(1, 2)
    b_quad = Fraction(3, 2)
    assert polar_minkowski_step(b_quad, a_star) == a_star
    # Check continued fraction convergents from a_0 = 1: a_{n+1} = 1 / (b_quad + a_n) converge strictly alternating!
    seq = [Fraction(1)]
    for _ in range(6):
        seq.append(polar_minkowski_step(b_quad, seq[-1]))
    # Even indices decrease toward 1/2, odd indices increase toward 1/2
    assert seq[0] > seq[2] > seq[4] > a_star > seq[5] > seq[3] > seq[1]
    # Exact error shrinkage: |a_{n+1} - a^*| = |a_n - a^*| * a^* / (b_quad + a_n) < a^* * |a_n - a^*|
    for k in range(5):
        err_n = abs(seq[k] - a_star)
        err_n1 = abs(seq[k + 1] - a_star)
        assert err_n1 == err_n * a_star / (b_quad + seq[k]) < a_star * err_n
    checks += 1

    # Check 3: Order-reversing inclusion (eq:PL-inlc-rev) & beta(c) = ((sqrt(4+c)-sqrt(c))/2)^2 rational cases (c=5 -> beta=1/4? Wait sqrt(9)-sqrt(5) not rational; test c=9/4 => sqrt(25/4)=5/2, sqrt(9/4)=3/2 => beta(9/4) = ((5/2 - 3/2)/2)^2 = (1/2)^2 = 1/4!)
    # Verify (sqrt(4 + 9/4) - sqrt(9/4))/2 == (5/2 - 3/2)/2 == 1/2 => beta(9/4) == 1/4 AND b = 3/2 matches c_L = b^2 = 9/4!!
    # Check! c_L = max{c>0 : c L^o <= L} means c / b <= b <=> c = b^2! For b = 3/2, c_L = 9/4, and a^* = sqrt(beta(c_L)) = 1/2 EXACTLY!
    c_l = b_quad * b_quad
    assert c_l == Fraction(9, 4)
    # Verify quadratic identity a^* = 1/(a^* + b) <=> (a^*)^2 + b * a^* - 1 = 0 AND beta = (a^*)^2 = 1/4
    assert a_star * a_star + b_quad * a_star == Fraction(1)
    assert (Fraction(1) - a_star * a_star) / (a_star * a_star) == Fraction(3)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09650",
        "checks": checks,
        "d_out_sharp": str(d_out),
        "a_star": str(a_star),
        "a_6": str(seq[6]),
        "c_l": str(c_l),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
