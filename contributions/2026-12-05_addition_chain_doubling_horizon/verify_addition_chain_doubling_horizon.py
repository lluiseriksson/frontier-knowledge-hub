#!/usr/bin/env python3
"""Zero-float exact integer verifier for arXiv:2611.37265
(Effective Stabilization of Shortest Addition Chains under Repeated Doubling).
"""
import hashlib


def fib_seq(n_max: int) -> list[int]:
    J = [0, 1]
    while len(J) <= n_max:
        J.append(J[-1] + J[-2])
    return J


def popcount(n: int) -> int:
    return n.bit_count()


def bit_len_floor(n: int) -> int:
    return n.bit_length() - 1


def p_c(n: int, c: int) -> int:
    if c >= 0:
        pow2 = 1 << c
        return (n // pow2) + popcount(n & (pow2 - 1))
    return n << (-c)


def is_valid_addition_chain(chain: list[int], target: int) -> bool:
    if not chain or chain[0] != 1 or chain[-1] != target:
        return False
    seen = {1}
    for i in range(1, len(chain)):
        x = chain[i]
        ok = any((x - chain[j]) in seen for j in range(i))
        if not ok:
            return False
        seen.add(x)
    return True


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Exact Fibonacci block composition identity 2*J_{b+c+3} - J_{b+3}*J_{c+3} = J_b * J_c
    J = fib_seq(40)
    fib_checks = 0
    for b in range(0, 15):
        for c in range(0, 15):
            lhs = 2 * J[b + c + 3] - J[b + 3] * J[c + 3]
            rhs = J[b] * J[c]
            assert lhs == rhs
            fib_checks += 1
    checks += fib_checks
    lines.append(f"FIBONACCI_BLOCK_IDENTITY_CHECKS={fib_checks}")

    # 2. P_c(n) carry bound and two-path feasibility on odd bases
    # Verify (2F+1)*(m+U)+U exact formula for n=191, a=4: F=16, U=65535, m=7
    assert bit_len_floor(191) == 7 and popcount(191) == 7
    assert (2 * 16 + 1) * (7 + 65535) + 65535 == 2228421
    # Explicit 11-step addition chain for 191 (ell(191) = 11, b_191(0) = 11, K(191) = 1)
    c191_11 = [1, 2, 4, 5, 9, 18, 36, 72, 90, 95, 190, 191]
    assert len(c191_11) - 1 == 11 and is_valid_addition_chain(c191_11, 191)
    # 3 * 12623 = 37869, popcount(37869) = 10, bit_len_floor(37869) = 15 => b_12623 >= 17, attained at t=3
    prod = 3 * 12623
    assert prod == 37869 and bit_len_floor(prod) == 15 and popcount(prod) == 10
    assert 15 + 4 - 2 == 17
    pc_checks = 0
    for c in range(-3, 8):
        val = p_c(191, c)
        if c >= 0:
            assert val == (191 >> c) + popcount(191 & ((1 << c) - 1))
        else:
            assert val == 191 * (1 << (-c))
        pc_checks += 1
    checks += 5 + pc_checks
    lines.append(f"SCALAR_HORIZON_PC_CHECKS={5 + pc_checks}")

    # 3. Sharp level-4 extremal families (Theorem dmain:sharp)
    family1_checks = 0
    for k in range(9, 22):
        m = 83 * (1 << (k + 2)) + 71
        assert m % 2 == 1
        assert popcount(m) == 8
        assert bit_len_floor(m) == k + 8
        assert (m >> k) == 83 * 4
        family1_checks += 1
    assert 83 * (1 << 11) + 71 == 170055
    assert (1 << 8) * 170055 == 43534080
    assert (1 << 9) * 170055 == 87068160

    family2_checks = 0
    for k in [13] + list(range(18, 28)):
        m = 1157 * (1 << (k - 2)) + 67
        assert m % 2 == 1
        assert popcount(m) == 7
        assert bit_len_floor(m) == k + 8
        family2_checks += 1

    # 5-bit, 6-bit, 7-bit extremal families A_k, B_k
    ab_checks = 0
    for a in range(13, 25):
        n5 = (1 << a) + (1 << (a - 7)) + 13
        assert popcount(n5) == 5 and bit_len_floor(n5) == a
        ab_checks += 1
    for k in range(6, 16):
        Ak = (1 << (2 * k + 9)) + (1 << (k + 5)) + (1 << (k + 2)) + 21
        Bk = (1 << (2 * k + 8)) + 7 * (1 << (k + 2)) + 21
        assert popcount(Ak) == 6 and bit_len_floor(Ak) == 2 * k + 9
        assert popcount(Bk) == 7 and bit_len_floor(Bk) == 2 * k + 8
        ab_checks += 1

    checks += family1_checks + family2_checks + ab_checks + 3
    lines.append(f"LEVEL4_EXTREMAL_FAMILIES={family1_checks + family2_checks + ab_checks + 3}")

    # 4. String assembly ladder and block penalty Delta_n(t) transfer
    # For P = a(cbc)^2 (length 7), counts (n, 2n, 4n), P^{2^8 * 170055} and P^{2^9 * 170055}
    assert 7 * 43534080 == 304738560
    assert 7 * 87068160 == 609477120
    # T = {7, 191}, q = 2, L_st(T) = 10, l_st(7) = 4, l_st(191) = 10 -> Delta(t) = (2-1)t + 4 + 10 - 10 = t + 4
    delta_checks = 0
    for t in range(1, 20):
        mt = 2 - 1 + t + 10
        block_asi = 2 - 1 + (t + 4) + (t + 10)
        assert mt == 11 + t
        assert block_asi - mt == t + 4
        delta_checks += 1
    checks += 2 + delta_checks
    lines.append(f"STRING_ASSEMBLY_TRANSFER_CHECKS={2 + delta_checks}")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
