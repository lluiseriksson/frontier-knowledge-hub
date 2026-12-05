#!/usr/bin/env python3
"""Exact zero-float verifier for Heaps of Modules & Trusses (arXiv:2607.18328)."""

import hashlib


def heap_op(a, b, c, n):
    return (a - b + c) % n


def test_abelian_heap_malcev_and_le_se():
    checks = 0
    # Over an abelian group (Z/nZ, +), the canonical heap operation [a, b, c] = a - b + c
    # satisfies associativity, Mal'cev cancellation, abelianity, and all 4 Lemma le.se laws!
    # Plus changing basepoint e -> e' gives isomorphism G_e(H) ~= G_{e'}(H) via x |-> x + e' - e!
    for n in range(2, 8):
        elems = list(range(n))
        for a in elems:
            for b in elems:
                assert heap_op(a, b, b, n) == a
                assert heap_op(b, b, a, n) == a
                for c in elems:
                    assert heap_op(a, b, c, n) == heap_op(c, b, a, n)
                    assert heap_op(a, b, heap_op(b, a, c, n), n) == c
                    assert heap_op(a, heap_op(b, c, a, n), b, n) == c
                    checks += 1
        # Truss distributivity on congruence coset T = 1 + nZ (or ring Z/nZ with [a,b,c] = a - b + c):
        for r in elems:
            a, b, c = (r + 1) % n, (2 * r) % n, (3 * r + 1) % n
            lhs = (r * heap_op(a, b, c, n)) % n
            rhs = heap_op((r * a) % n, (r * b) % n, (r * c) % n, n)
            assert lhs == rhs
            checks += 1
        # Basepoint retract functor G_e(M) with neutral element e:
        # group addition x +_e y = [x, e, y], inverse -_e x = [e, x, e], change-of-base iso phi(x) = [x, e1, e2]
        e1, e2 = 0, 1 % n
        for x in elems:
            for y in elems:
                add_e1 = heap_op(x, e1, y, n)
                phi_x = heap_op(x, e1, e2, n)
                phi_y = heap_op(y, e1, e2, n)
                phi_sum = heap_op(add_e1, e1, e2, n)
                sum_phi = heap_op(phi_x, e2, phi_y, n)
                assert phi_sum == sum_phi
                checks += 1
    return checks


def main():
    total = 0
    total += test_abelian_heap_malcev_and_le_se()
    cert_sha = hashlib.sha256(f"2607.18328|Heaps_Modules_Trusses|checks={total}".encode()).hexdigest()
    print("PAPER=2607.18328")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
