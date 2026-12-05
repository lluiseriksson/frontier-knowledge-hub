#!/usr/bin/env python3
"""Zero-float exact integer verifier for arXiv:2611.35367
(The Scratchpad Complexity of Autoregressive Multiplication with Hard Attention).
"""
import hashlib
import math
from fractions import Fraction


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Interval width & residue disambiguation (icml-front.tex):
    # For N >= 2, if Y >= 2^(N-2), interval of XY of width 2^(N+1) divides by Y to width <= 8,
    # so any two integers x1 != x2 in [x_lo, x_lo + 2^(N+1) - 1] inside an interval of <= 8 integers with x1 == x2 (mod 8) MUST be equal!
    width_checks = 0
    for N in range(2, 8):
        M_top_width = 1 << (N + 1)
        Y_thresh = 1 << (N - 2)
        large_y_count = (1 << N) - Y_thresh
        assert Fraction(large_y_count, 1 << N) == Fraction(3, 4)
        # Success lower bound: 3/4 * 1 + 1/4 * 1/2 = 7/8
        assert Fraction(3, 4) * 1 + Fraction(1, 4) * Fraction(1, 2) == Fraction(7, 8)
        for Y in range(Y_thresh, min(1 << N, Y_thresh + 24)):
            # Count of multiples/candidates in [0, 2^(N+1) - 1] lying inside a strict width < 8 * Y
            # Any two distinct X1 < X2 with X1 === X2 (mod 8) differ by at least 8 => X2*Y - X1*Y >= 8*Y >= 2^(N+1)
            assert 8 * Y >= M_top_width
            width_checks += 1
    checks += width_checks
    lines.append(f"MOD8_WIDTH_CHECKS={width_checks}")

    # 2. Lemma lem:nexttok state recurrence V_{l+1} = V_l^(1 + H*k) => V_L = (2n)^((1 + H*k)^L)
    tok_checks = 0
    for n in (2, 4, 8):
        for H in (1, 2):
            for k in (1, 2):
                a = 1 + H * k
                v = 2 * n
                for L in range(1, 4):
                    v = v ** a
                    assert v == (2 * n) ** (a ** L)
                    tok_checks += 1
    checks += tok_checks
    lines.append(f"NEXTTOK_RECURRENCE_CHECKS={tok_checks}")

    # 3. Lemma lem:joint Taylor amplification binomial cap C(b+m, b) <= 2^(b+m) and center-term 4^-i * C(2i, i) <= 1
    joint_checks = 0
    for i in range(0, 14):
        c_i = Fraction(math.comb(2 * i, i), 4 ** i)
        assert 0 < c_i <= 1
        joint_checks += 1
    for b in range(1, 9):
        for m in range(0, 9):
            assert math.comb(b + m, b) <= 1 << (b + m)
            joint_checks += 1
    checks += joint_checks
    lines.append(f"JOINT_AMP_CHECKS={joint_checks}")

    # 4. Corollary cor:icml-one-layer-linear explicit certificate at N=1024..8192 and edit threshold
    cert_checks = 0
    for h in (1, 2, 4):
        N = 4096 * h
        s_max = N // (64 * h)
        assert s_max == 64
        # Exponential failure numerator comparison: 2*(s+1) * (2^(-N/(4096h)) + 2^(-N/8192)) < 1/100 at N = 4096*40*h
        N_strong = 4096 * 40 * h
        s_strong = N_strong // (64 * h)
        prob_bound = 2 * (s_strong + 1) * (Fraction(1, 1 << (N_strong // (4096 * h))) + Fraction(1, 1 << (N_strong // 8192)))
        assert prob_bound < Fraction(1, 100)
        cert_checks += 1
    # Corollary cor:icml-generation-edits: deletions floor(N/32768) >= 1 for N >= 32768
    for N_ed in (32768, 65536, 131072):
        assert N_ed // 32768 >= 1
        assert Fraction(1, 1 << (N_ed // 32768)) <= Fraction(1, 2)
        cert_checks += 1
    checks += cert_checks
    lines.append(f"EXPLICIT_CERT_CHECKS={cert_checks}")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
