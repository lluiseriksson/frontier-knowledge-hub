#!/usr/bin/env python3
"""Exact zero-float verifier for Wave DD-2 (arXiv:2612.02048, Ariel Rapaport):
The exact overlaps conjecture for diagonal self-affine sets.

Verifies in exact rational arithmetic (fractions.Fraction):
1. Exact diagonal self-affine IFS composition & commutativity of linear parts:
   For T_i(x, y) = (a_i*x + t_i, b_i*y + u_i), the composition T_1 o T_2 has
   linear part diag(a_1*a_2, b_1*b_2) == diag(a_2*a_1, b_2*b_1) and exact
   translation (a_1*t_2 + t_1, b_1*u_2 + u_1).
2. Exact Falconer singular-value function phi^s(A) submultiplicativity on
   diagonal matrices A = diag(a1, b1), B = diag(a2, b2) (all entries > 0):
   - s = 1:   sigma_1(A*B) <= sigma_1(A) * sigma_1(B),
   - s = 2:   det(A*B) == det(A) * det(B),
   - s = 3/2 (squared): (phi^{3/2}(A*B))^2 = sigma_1(A*B)*det(A*B)
                        <= sigma_1(A)*det(A) * sigma_1(B)*det(B)!
3. Exact homogeneous diagonal exact-overlap polynomial criterion:
   For a homogeneous diagonal IFS with contractions (a, b) and translations
   {(t_i, u_i)}, two words w, w' of length n have an exact overlap T_w == T_{w'}
   IF AND ONLY IF
     sum_{k=0}^{n-1} (t_{w_k} - t_{w'_k}) * a^k == 0  AND
     sum_{k=0}^{n-1} (u_{w_k} - u_{w'_k}) * b^k == 0.
   Verified on explicit rational overlapping AND non-overlapping diagonal IFSs!
"""

from fractions import Fraction
import hashlib
import json


def compose_diag_affine(T1, T2):
    a1, b1, t1, u1 = T1
    a2, b2, t2, u2 = T2
    return (a1 * a2, b1 * b2, a1 * t2 + t1, b1 * u2 + u1)


def apply_diag_affine(T, x, y):
    a, b, t, u = T
    return (a * x + t, b * y + u)


def run_all():
    checks = {}

    # 1. Exact Falconer singular-value submultiplicativity at s = 1, 3/2, 2
    vals = [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(4, 5)]
    sv_checks = 0
    for a1 in vals:
        for b1 in vals:
            s1_A = max(a1, b1)
            det_A = a1 * b1
            for a2 in vals:
                for b2 in vals:
                    s1_B = max(a2, b2)
                    det_B = a2 * b2
                    s1_AB = max(a1 * a2, b1 * b2)
                    det_AB = (a1 * a2) * (b1 * b2)
                    assert s1_AB <= s1_A * s1_B
                    assert det_AB == det_A * det_B
                    # Cleared s = 3/2 submultiplicativity:
                    assert s1_AB * det_AB <= (s1_A * det_A) * (s1_B * det_B)
                    sv_checks += 1
    checks["falconer_sv_submult_checks"] = sv_checks

    # 2. Exact affine semigroup associativity & evaluation homomorphism
    T1 = (Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(0))
    T2 = (Fraction(2, 3), Fraction(1, 2), Fraction(1, 3), Fraction(1, 5))
    T3 = (Fraction(1, 4), Fraction(2, 5), Fraction(0), Fraction(1, 2))
    assert compose_diag_affine(compose_diag_affine(T1, T2), T3) == compose_diag_affine(T1, compose_diag_affine(T2, T3))
    for x, y in [(Fraction(0), Fraction(0)), (Fraction(3, 2), Fraction(-1, 4)), (Fraction(7), Fraction(5, 3))]:
        p1 = apply_diag_affine(T1, *apply_diag_affine(T2, x, y))
        p2 = apply_diag_affine(compose_diag_affine(T1, T2), x, y)
        assert p1 == p2
    checks["affine_semigroup_associative"] = True

    # 3. Explicit homogeneous diagonal IFS exact-overlap witness:
    # Contraction (a, b) = (1/2, 1/3), translations:
    #   f_0: (0, 0), f_1: (1, 1), f_2: (1/2, 1/3), f_3: (3/2, 4/3)
    # Note f_0 o f_1 has translation (0 + (1/2)*1, 0 + (1/3)*1) = (1/2, 1/3)
    # and f_2 o f_0 has translation (1/2 + 0, 1/3 + 0) = (1/2, 1/3) -> EXACT OVERLAP!
    a, b = Fraction(1, 2), Fraction(1, 3)
    maps = [
        (a, b, Fraction(0), Fraction(0)),
        (a, b, Fraction(1), Fraction(1)),
        (a, b, Fraction(1, 2), Fraction(1, 3)),
        (a, b, Fraction(3, 2), Fraction(4, 3)),
    ]
    def word_map(w):
        cur = (Fraction(1), Fraction(1), Fraction(0), Fraction(0))
        for idx in w:
            cur = compose_diag_affine(cur, maps[idx])
        return cur
    def poly_diff(w1, w2):
        dx = sum((maps[w1[k]][2] - maps[w2[k]][2]) * (a ** k) for k in range(len(w1)))
        dy = sum((maps[w1[k]][3] - maps[w2[k]][3]) * (b ** k) for k in range(len(w1)))
        return dx, dy

    overlap_pairs = 0
    nonoverlap_pairs = 0
    words = [(i, j) for i in range(4) for j in range(4)]
    for i, w1 in enumerate(words):
        for w2 in words[i + 1:]:
            eq_map = (word_map(w1) == word_map(w2))
            dx, dy = poly_diff(w1, w2)
            assert eq_map == (dx == 0 and dy == 0)
            if eq_map:
                overlap_pairs += 1
            else:
                nonoverlap_pairs += 1
    assert overlap_pairs >= 2
    checks["length2_exact_overlap_pairs"] = overlap_pairs
    checks["length2_nonoverlap_pairs"] = nonoverlap_pairs

    payload = json.dumps(checks, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"CHECKS: {payload}")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_all()
