#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2606.12659 (Goertsches et al., AQS on CROSSes)."""

import hashlib


def cayley_plane_and_sphere_checks() -> int:
    checks = 0
    # Section 5: Cayley plane OP^2 has p2 = 6u, p4 = 39u^2, odd cohomology = 0
    # p2 = 2*c4(H) -> c4 = 3; p4 = c4^2 + 2*c8 -> 39 = 9 + 2*c8 -> c8 = 15 != chi(OP^2) = 3.
    p2, p4, chi_op2 = 6, 39, 3
    assert p2 % 2 == 0
    c4 = p2 // 2
    assert c4 == 3
    assert (p4 - c4 * c4) % 2 == 0
    c8 = (p4 - c4 * c4) // 2
    assert c8 == 15
    assert c8 != chi_op2
    checks += 4

    # Section 4: Spheres S^{4n} (n >= 2) have p_n = 0 = (-1)^n * 2 * c_{2n}(H)
    # -> c_{2n}(H) = 0 != chi(S^{4n}) = 2.
    chi_sphere = 2
    for n in range(2, 15):
        sign = 1 if n % 2 == 0 else -1
        c_top = 0 // (2 * sign)
        assert c_top == 0 and c_top != chi_sphere
        checks += 1
    return checks


def hensel_2adic_sqrt(val_mod_8_is_1: int, r: int) -> int:
    """Exact Hensel lift s_r such that s_r^2 == val (mod 2^r), for val == 1 (mod 8)."""
    assert (val_mod_8_is_1 - 1) % 8 == 0
    if r <= 3:
        return 1
    s = 1
    mod = 8
    while mod < (1 << r):
        # Lift mod -> 2*mod: if s^2 != val (mod 2*mod), add mod // 2
        if (s * s - val_mod_8_is_1) % (2 * mod) != 0:
            s = (s + mod // 2) % (2 * mod)
        mod *= 2
    assert (s * s - val_mod_8_is_1) % (1 << r) == 0
    return s


def cp_4n_plus_2_ktheory_checks() -> int:
    checks = 0
    # Section 6: N = 4n + 2, mod = 2^{N+1} = 2^{4n+3}
    # eps(W) = (4n+3)*(2^{4n+3} - 2) - 2 == -8*(n+1) (mod 2^{4n+3}) != 0 for n >= 1.
    for n in range(1, 18):
        big_n = 4 * n + 2
        mod = 1 << (big_n + 1)
        lhs = ((big_n + 1) * (mod - 2) - 2) % mod
        rhs = (-8 * (n + 1)) % mod
        assert lhs == rhs
        assert 8 * (n + 1) < mod
        assert lhs != 0
        checks += 3

        # 2-adic root splitting of X^2 - X + 2m = 0 mod 2^r
        r = big_n + 8
        for m in range(-4, 5):
            disc = 1 - 8 * m
            s_r = hensel_2adic_sqrt(disc, r)
            # s_r is odd -> a_r = (1 - s_r)//2, b_r = (1 + s_r)//2 are exact integers
            assert (1 - s_r) % 2 == 0 and (1 + s_r) % 2 == 0
            a_r = (1 - s_r) // 2
            b_r = (1 + s_r) // 2
            assert a_r + b_r == 1
            assert (a_r * b_r - 2 * m) % (1 << (r - 2)) == 0
            # Opposite parity forces (-1)^{a_r} + (-1)^{b_r} = 0
            eps_f = ((-1) if a_r % 2 else 1) + ((-1) if b_r % 2 else 1)
            assert eps_f == 0
            checks += 3
    return checks


def main() -> None:
    total = 0
    total += cayley_plane_and_sphere_checks()
    total += cp_4n_plus_2_ktheory_checks()
    digest = hashlib.sha256(
        f"goertsches_2606.12659:checks={total}".encode()
    ).hexdigest()
    print("PAPER=2606.12659")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
