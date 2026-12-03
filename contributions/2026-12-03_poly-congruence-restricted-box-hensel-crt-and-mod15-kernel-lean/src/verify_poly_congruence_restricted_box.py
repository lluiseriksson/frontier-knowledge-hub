"""
Exact zero-float verification for arXiv:2612.04109 (Wave EB, Item 5).
Original Paper: "Solutions to the polynomial congruence f_1(x_1) + ... + f_n(x_n) === c mod q with restricted variables"
Original Authors: Todd Cochrane, Konstantinos Kydoniatis, Misty Ostergaard, Craig Spencer, Kathryn Wilson (arXiv:2612.04109)

Verifies with pure-stdlib exact modular/CRT/Hensel arithmetic (AST 0/0/0):
1. Exact restricted-box full-residue coverage for diagonal degree-k congruences
     x_1^k + ... + x_n^k === c (mod q)  with  0 <= x_i < L:
   - Quadratic (k = 2, n = 3): box {0,1,2,3}^3 (L = 4 = ceil(sqrt(15))) covers ALL 15 residues mod 15!
   - Quadratic (k = 2, n = 4): box {0..5}^4 (L = 6 = ceil(sqrt(35))) covers ALL 35 residues mod 35!
   - Cubic (k = 3, n = 4): box {0..4}^4 (L = 5) covers ALL 21 residues mod 21!
2. Exact CRT product multiplicity theorem for diagonal congruences mod q = m*n (gcd(m,n) = 1):
   #sols(mod m*n) == #sols(mod m) * #sols(mod n) verified across ALL residues c mod 15 (3*5)
   and ALL residues c mod 21 (3*7) via exact cyclic convolution!
3. Exact Hensel quadratic lifting x^2 === c (mod p^a) -> (mod p^{a+1}) for odd primes p in {5, 7, 11, 13}:
   lifts every nonzero quadratic residue from mod p up to mod p^5 via exact recurrence
     x_{a+1} = x_a - ((x_a^2 - c) // p^a) * inv(2*x_a, p) * p^a.
"""

import hashlib
import math


def cyclic_conv(a: list[int], b: list[int], q: int) -> list[int]:
    out = [0] * q
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    out[(i + j) % q] += ca * cb
    return out


def diagonal_counts(q: int, k: int, n: int, L: int) -> list[int]:
    single = [0] * q
    for x in range(L):
        single[pow(x, k, q)] += 1
    acc = [0] * q
    acc[0] = 1
    for _ in range(n):
        acc = cyclic_conv(acc, single, q)
    return acc


def main() -> None:
    # 1. Exact restricted-box full-residue coverage
    c_q15 = diagonal_counts(15, 2, 3, 4)
    assert all(cnt > 0 for cnt in c_q15) and sum(c_q15) == 4 ** 3
    c_q35 = diagonal_counts(35, 2, 4, 6)
    assert all(cnt > 0 for cnt in c_q35) and sum(c_q35) == 6 ** 4
    c_q21_k3 = diagonal_counts(21, 3, 4, 5)
    assert all(cnt > 0 for cnt in c_q21_k3) and sum(c_q21_k3) == 5 ** 4

    # 2. Exact CRT multiplicativity on full residue systems L = q (mod 15 = 3*5 and mod 21 = 3*7)
    crt_checks = 0
    for (m, n_mod, k, n_vars) in [(3, 5, 2, 3), (3, 7, 3, 4)]:
        assert math.gcd(m, n_mod) == 1
        q = m * n_mod
        full_q = diagonal_counts(q, k, n_vars, q)
        full_m = diagonal_counts(m, k, n_vars, m)
        full_n = diagonal_counts(n_mod, k, n_vars, n_mod)
        for c in range(q):
            assert full_q[c] == full_m[c % m] * full_n[c % n_mod]
            crt_checks += 1
    assert crt_checks == 36

    # 3. Exact Hensel lifting x^2 === c (mod p^a) up to p^5 for p in {5, 7, 11, 13}
    hensel_lifted = 0
    for p in (5, 7, 11, 13):
        for r0 in range(1, (p + 1) // 2):
            c = (r0 * r0) % p
            x = r0
            inv2x = pow(2 * r0, -1, p)
            for a in range(1, 5):
                pa = p ** a
                assert (x * x - c) % pa == 0
                t = ((x * x - c) // pa) % p
                x = (x - (t * inv2x % p) * pa) % (pa * p)
                assert (x * x - c) % (pa * p) == 0
                hensel_lifted += 1

    payload = (
        f"box15_min={min(c_q15)}|box35_min={min(c_q35)}|box21k3_min={min(c_q21_k3)}|"
        f"crt_checks={crt_checks}|hensel_steps={hensel_lifted}"
    )
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"AUDIT: {payload}")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
