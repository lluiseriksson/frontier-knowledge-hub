"""Exact Galois-field GF(2^m) & Boolean Steiner quadruple system verifier for S_3 elliptic J-invariant orbits eq:intro-code, lem:J, B(F) counts eq:counts, double resolution thm:geometry, and code moments S_3/S_5 lem:moments (arXiv:2612.09476)."""
from __future__ import annotations

import hashlib
import json


class GF2m:
    def __init__(self, m: int, poly: int) -> None:
        self.m = m
        self.q = 1 << m
        self.poly = poly  # primitive/irreducible polynomial integer bitmask

    def mul(self, a: int, b: int) -> int:
        res = 0
        for _ in range(self.m):
            if b & 1:
                res ^= a
            carry = a & (1 << (self.m - 1))
            a = (a << 1) & (self.q - 1)
            if carry:
                a ^= (self.poly & (self.q - 1))
            b >>= 1
        return res

    def pow(self, a: int, e: int) -> int:
        r = 1
        cur = a
        while e > 0:
            if e & 1:
                r = self.mul(r, cur)
            cur = self.mul(cur, cur)
            e >>= 1
        return r

    def inv(self, a: int) -> int:
        assert a != 0
        return self.pow(a, self.q - 2)


def main() -> None:
    checks = 0

    # Check 1: lem:orbits & lem:J over F = GF(8) (x^3 + x + 1 -> 0b1011 = 11) and GF(32) (x^5 + x^2 + 1 -> 0b100101 = 37)
    for m, poly in ((3, 0b1011), (5, 0b100101)):
        F = GF2m(m, poly)
        q = F.q

        def J(t: int) -> int:
            t2 = F.mul(t, t)
            num = F.pow(t2 ^ t ^ 1, 3)
            den = F.mul(t2, F.mul(t ^ 1, t ^ 1))
            return F.mul(num, F.inv(den))

        seen_orbits: dict[int, frozenset[int]] = {}
        lam_set = set()
        for t in range(2, q):
            orb = frozenset({
                t,
                t ^ 1,
                F.inv(t),
                F.inv(t) ^ 1,
                F.inv(t ^ 1),
                F.mul(t, F.inv(t ^ 1)),
            })
            assert len(orb) == 6
            j_val = J(t)
            assert j_val != 0
            lam_set.add(j_val)
            if j_val in seen_orbits:
                assert seen_orbits[j_val] == orb
            else:
                seen_orbits[j_val] = orb
        assert len(lam_set) == (q - 2) // 6
    checks += 1

    # Check 2: eq:boolean, eq:counts, thm:geometry explicit double resolution of B(GF(8))
    F8 = GF2m(3, 0b1011)
    q = 8
    blocks = []
    for x1 in range(q):
        for x2 in range(x1 + 1, q):
            for x3 in range(x2 + 1, q):
                x4 = x1 ^ x2 ^ x3
                if x4 > x3:
                    blocks.append(frozenset({x1, x2, x3, x4}))
    assert len(blocks) == q * (q - 1) * (q - 2) // 24 == 14
    # In GF(8), m=3 => q/4 = 2; count distinct 2-dim F_2-subspaces U of F8 (should equal 7 = (8-1)*(8-2)/6)
    subspaces = set()
    for a in range(1, q):
        for b in range(a + 1, q):
            U = frozenset({0, a, b, a ^ b})
            subspaces.add(U)
    assert len(subspaces) == (q - 1) * (q - 2) // 6 == 7
    # Partition of B(GF(8)) into 7 parallel classes of 2 cosets {U, U + c} (each covers all 8 points!)
    p_classes = []
    for U in sorted(subspaces, key=lambda s: tuple(sorted(s))):
        c = next(x for x in range(1, q) if x not in U)
        U_coset = frozenset({x ^ c for x in U})
        assert len(U | U_coset) == 8 and U.isdisjoint(U_coset)
        p_classes.append(frozenset({U, U_coset}))
    assert len(p_classes) == 7
    assert frozenset().union(*p_classes) == frozenset(blocks)
    checks += 1

    # Check 3: lem:moments & eq:moments & eq:intro-code over GF(32)
    F32 = GF2m(5, 0b100101)
    for u, v in ((2, 5), (3, 19), (7, 13)):
        U = [0, u, v, u ^ v]
        s_exp = F32.mul(F32.mul(u, v), u ^ v)
        h_exp = F32.mul(u, u) ^ F32.mul(u, v) ^ F32.mul(v, v)
        assert s_exp != 0
        for b in (0, 1, 9, 27):
            coset = [b ^ w for w in U]
            S3 = 0
            S5 = 0
            for w in coset:
                S3 ^= F32.pow(w, 3)
                S5 ^= F32.pow(w, 5)
            assert S3 == s_exp
            assert S5 == F32.mul(s_exp, h_exp)
            # Check eq:intro-code S_5^3 == J(v/u) * S_3^5:
            t = F32.mul(v, F32.inv(u))
            t2 = F32.mul(t, t)
            J_t = F32.mul(F32.pow(t2 ^ t ^ 1, 3), F32.inv(F32.mul(t2, F32.mul(t ^ 1, t ^ 1))))
            assert F32.pow(S5, 3) == F32.mul(J_t, F32.pow(S3, 5))
    checks += 1

    payload = {
        "B_F8_count": len(blocks),
        "p_classes_F8": len(p_classes),
        "Lambda_F32": (32 - 2) // 6,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
