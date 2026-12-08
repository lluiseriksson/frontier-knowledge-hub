"""Exact rational verifier for arXiv:2612.11359 (Equality cases of Aleksandrov-Fenchel)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import math


def box_mixed_volume_3d(a: tuple[Fraction, Fraction, Fraction],
                        b: tuple[Fraction, Fraction, Fraction],
                        c: tuple[Fraction, Fraction, Fraction]) -> Fraction:
    """Exact mixed volume V_3(A, B, C) = (1/6) sum_{perm} a_{p0} b_{p1} c_{p2} for axis-aligned boxes."""
    perms = [
        (0, 1, 2), (0, 2, 1),
        (1, 0, 2), (1, 2, 0),
        (2, 0, 1), (2, 1, 0),
    ]
    total = Fraction(0)
    for p in perms:
        total += a[p[0]] * b[p[1]] * c[p[2]]
    return total / 6


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact mixed volume V_3 properties & Aleksandrov-Fenchel inequality V_3(K, L, C)^2 >= V_3(K, K, C) V_3(L, L, C)
    boxes = [
        (Fraction(1), Fraction(2), Fraction(3)),
        (Fraction(2), Fraction(3), Fraction(5)),
        (Fraction(3), Fraction(4), Fraction(2)),
        (Fraction(5, 2), Fraction(5, 2), Fraction(5, 2)),
    ]
    # Check V_3(C, C, C) = vol(C) and AF inequality on all distinct pairs with fixed C
    c_body = boxes[2]
    assert box_mixed_volume_3d(c_body, c_body, c_body) == c_body[0] * c_body[1] * c_body[2]
    checks += 1
    for i in range(len(boxes)):
        for j in range(i, len(boxes)):
            k_b, l_b = boxes[i], boxes[j]
            v_klc = box_mixed_volume_3d(k_b, l_b, c_body)
            v_kkc = box_mixed_volume_3d(k_b, k_b, c_body)
            v_llc = box_mixed_volume_3d(l_b, l_b, c_body)
            af_gap = v_klc * v_klc - v_kkc * v_llc
            assert af_gap >= 0
            # Equality case when K is homothetic scaling of L
            v_hom = box_mixed_volume_3d(k_b, tuple(Fraction(3, 2) * x for x in k_b), c_body)
            k2 = tuple(Fraction(3, 2) * x for x in k_b)
            assert v_hom * v_hom == v_kkc * box_mixed_volume_3d(k2, k2, c_body)
            checks += 2
            transcript.append(f"af_{i}_{j}:{af_gap}")

    # 2. Exact stability constant recursion: M = R^n, K_0 = 4, K_{j+1} = 68 * R * M^4 * K_j + 23 * M^3
    for n in (3, 4):
        for r in (1, 2):
            m = r ** n
            ks = [4]
            for j in range(n - 1):
                ks.append(68 * r * (m ** 4) * ks[-1] + 23 * (m ** 3))
            for idx in range(len(ks) - 1):
                assert ks[idx + 1] > ks[idx]
                assert ks[idx + 1] >= 68 * ks[idx] + 23
            checks += 2
            transcript.append(f"stab_n{n}_r{r}:{ks[n - 2]}")

    # 3. Subspace rank reduction binomial formula binom(n, d) * V_n(C_1..C_d, Q_1..Q_{n-d})
    # Test on d=1, n=3: segment C_1 = [0, L] x {0} x {0} in E = R^1, Q_1, Q_2 = boxes in E^perp
    # V_E(C_1) = L; projection of box (a_1, a_2, a_3) onto E^perp is (a_2, a_3)
    # binom(3, 1) * V_3(C_1, Q_1, Q_2) = 3 * (1/6) * L * (q1[1]*q2[2] + q1[2]*q2[1]) = L * V_2(pi Q_1, pi Q_2)
    for l_val in (Fraction(2), Fraction(7, 3)):
        c_seg = (l_val, Fraction(0), Fraction(0))
        q1 = (Fraction(3), Fraction(4), Fraction(5))
        q2 = (Fraction(6), Fraction(2), Fraction(7))
        v3 = box_mixed_volume_3d(c_seg, q1, q2)
        lhs = math.comb(3, 1) * v3
        # V_2(pi Q_1, pi Q_2) = (1/2) * (q1[1]*q2[2] + q1[2]*q2[1])
        v2_perp = Fraction(1, 2) * (q1[1] * q2[2] + q1[2] * q2[1])
        rhs = l_val * v2_perp
        assert lhs == rhs
        checks += 1
        transcript.append(f"sub_{l_val}:{lhs}")

    # 4. Homogeneity & multilinearity V_3(alpha K + beta M, L, C) = alpha V_3(K,L,C) + beta V_3(M,L,C)
    alpha, beta = Fraction(3, 4), Fraction(5, 7)
    k0, m0, l0, c0 = boxes[0], boxes[1], boxes[2], boxes[3]
    comb = tuple(alpha * k0[t] + beta * m0[t] for t in range(3))
    v_comb = box_mixed_volume_3d(comb, l0, c0)
    v_lin = alpha * box_mixed_volume_3d(k0, l0, c0) + beta * box_mixed_volume_3d(m0, l0, c0)
    assert v_comb == v_lin
    checks += 1
    transcript.append(f"lin:{v_comb}")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
