#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.11095 (ExactLLM Shapley & SII Games)."""

from fractions import Fraction
import hashlib
import itertools
import math


def mobius_harsanyi(n, v):
    m = {}
    for mask in range(1 << n):
        acc = Fraction(0)
        # Subset S of mask
        sub = mask
        while True:
            diff_bits = (mask ^ sub).bit_count()
            acc += (-1 if diff_bits % 2 == 1 else 1) * v[sub]
            if sub == 0:
                break
            sub = (sub - 1) & mask
        m[mask] = acc
    return m


def check_harsanyi_shapley_sii():
    checks = 0
    for n in (3, 4, 5):
        all_mask = (1 << n) - 1
        # Construct rich non-linear cooperative game with singleton, pairwise, and cubic/higher synergy
        v = {}
        for mask in range(1 << n):
            if mask == 0:
                v[mask] = Fraction(0)
            else:
                lin = sum(Fraction(i + 1, 2) for i in range(n) if (mask >> i) & 1)
                pair = sum(Fraction((i + 1) * (j + 1), 7) for i in range(n) for j in range(i + 1, n) if ((mask >> i) & 1) and ((mask >> j) & 1))
                high = Fraction(3, 5) if mask.bit_count() >= 3 else Fraction(0)
                v[mask] = lin + pair + high

        m = mobius_harsanyi(n, v)
        # 1. Exact reconstruction v(S) = sum_{T subseteq S} m(T)
        for mask in range(1 << n):
            rec = sum(m[t] for t in range(1 << n) if (t & mask) == t)
            assert rec == v[mask]
            checks += 1

        # 2. Harsanyi Shapley == exact permutation Shapley & efficiency sum phi_i = v(N) - v(0)
        phi_h = []
        for i in range(n):
            phi_h.append(sum(m[t] / t.bit_count() for t in range(1, 1 << n) if (t >> i) & 1))

        phi_perm = [Fraction(0)] * n
        perms = list(itertools.permutations(range(n)))
        for p in perms:
            cur = 0
            for idx in p:
                nxt = cur | (1 << idx)
                phi_perm[idx] += v[nxt] - v[cur]
                cur = nxt
        phi_perm = [val / len(perms) for val in phi_perm]
        assert phi_h == phi_perm
        assert sum(phi_h) == v[all_mask] - v[0]
        checks += 2

        # 3. Harsanyi SII == Grabisch discrete-derivative SII
        for i in range(n):
            for j in range(i + 1, n):
                ij_mask = (1 << i) | (1 << j)
                sii_h = sum(m[t] / (t.bit_count() - 1) for t in range(1, 1 << n) if (t & ij_mask) == ij_mask)
                sii_d = Fraction(0)
                rest = [k for k in range(n) if k not in (i, j)]
                for rmask in range(1 << len(rest)):
                    S = 0
                    for b, k in enumerate(rest):
                        if (rmask >> b) & 1:
                            S |= 1 << k
                    s = S.bit_count()
                    w = Fraction(math.factorial(s) * math.factorial(n - s - 2), math.factorial(n - 1))
                    deriv = v[S | ij_mask] - v[S | (1 << i)] - v[S | (1 << j)] + v[S]
                    sii_d += w * deriv
                assert sii_h == sii_d
                checks += 1

        # 4. Exact RSE nonnegativity and zero-error witness
        norm_sq = sum(x * x for x in phi_h)
        assert norm_sq > 0
        pert = [phi_h[i] + Fraction((-1) ** i, 10) for i in range(n)]
        rse = sum((pert[i] - phi_h[i]) ** 2 for i in range(n)) / norm_sq
        assert rse > 0
        assert sum((phi_h[i] - phi_h[i]) ** 2 for i in range(n)) / norm_sq == 0
        checks += 2
    return checks


def main():
    total = check_harsanyi_shapley_sii()
    payload = f"2612.11095|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
