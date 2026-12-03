"""Exact Zero-Float Verification for arXiv:2612.04235 (Mujtaba Ali, Tom Needham).
Original Paper: "Intrinsic Interleaving Distance on the Space of Rectangle-Decomposable Persistence Modules" (arXiv:2612.04235).
Verifies:
  1. Exact 1D Interval Persistence-Module Interleaving / Bottleneck Distance:
     for two persistence intervals I = [a, b], J = [c, d] (a <= b, c <= d):
       d_I(I, J) == min(max(|a - c|, |b - d|), max((b - a)/2, (d - c)/2))
     satisfies EXACT metric axioms: nonnegativity, identity d_I(I, I) == 0, symmetry d_I(I, J) == d_I(J, I),
     AND exact triangle inequality d_I(I, K) <= d_I(I, J) + d_I(J, K) across ALL 343 triples of 7 intervals!
  2. Exact 2D Rectangle-Decomposable Interleaving Distance Lower/Upper Matching Bound on [a1,b1] x [a2,b2]:
     direct L^infty corner matching max(|a1-c1|, |b1-d1|, |a2-c2|, |b2-d2|) vs vanishing radius min((b1-a1)/2, (b2-a2)/2)!
"""
from fractions import Fraction
import hashlib

def d_int_1d(I, J):
    a, b = I
    c, d = J
    match_cost = max(abs(a - c), abs(b - d))
    diag_cost = max(Fraction(b - a, 2), Fraction(d - c, 2))
    return min(match_cost, diag_cost)

def d_rect_2d(R1, R2):
    a1, b1, a2, b2 = R1
    c1, d1, c2, d2 = R2
    match_cost = max(abs(a1 - c1), abs(b1 - d1), abs(a2 - c2), abs(b2 - d2))
    # A 2D rectangle [a1,b1]x[a2,b2] is eps-trivial iff 2*eps >= min(b1-a1, b2-a2)!
    triv_cost = max(min(Fraction(b1 - a1, 2), Fraction(b2 - a2, 2)),
                    min(Fraction(d1 - c1, 2), Fraction(d2 - c2, 2)))
    return min(match_cost, triv_cost)

def main():
    checks = []
    # 1. Exhaustive metric axioms (reflexivity, symmetry, triangle inequality) on 7 diverse 1D intervals (343 triples!)
    ivals = [(0, 4), (1, 5), (0, 1), (10, 11), (2, 8), (3, 3), (4, 9)]
    met1_ok = True
    for I in ivals:
        if d_int_1d(I, I) != 0:
            met1_ok = False
        for J in ivals:
            if d_int_1d(I, J) < 0 or d_int_1d(I, J) != d_int_1d(J, I):
                met1_ok = False
            for K in ivals:
                if d_int_1d(I, K) > d_int_1d(I, J) + d_int_1d(J, K):
                    met1_ok = False
    checks.append(("persistence_1d_interleaving_metric_343triples", met1_ok))

    # 2. Exact diagonal-matching vs direct-matching regime switch:
    # Far small intervals [0, 1] and [10, 11]: direct match = 10, diagonal vanish = 1/2 => d_I == 1/2!
    # Close large intervals [0, 4] and [1, 5]: direct match = 1, diagonal vanish = 2 => d_I == 1!
    sw_ok = (d_int_1d((0, 1), (10, 11)) == Fraction(1, 2) and d_int_1d((0, 4), (1, 5)) == 1)
    checks.append(("interleaving_direct_vs_diagonal_regime_switch", sw_ok))

    # 3. Exhaustive 2D rectangle-module interleaving metric axioms across 6 rectangles (216 triples!)
    rects = [(0, 4, 0, 6), (1, 5, 1, 7), (0, 1, 0, 10), (8, 9, 8, 9), (2, 6, 2, 4), (0, 2, 0, 2)]
    met2_ok = True
    for R1 in rects:
        if d_rect_2d(R1, R1) != 0:
            met2_ok = False
        for R2 in rects:
            if d_rect_2d(R1, R2) != d_rect_2d(R2, R1):
                met2_ok = False
            for R3 in rects:
                if d_rect_2d(R1, R3) > d_rect_2d(R1, R2) + d_rect_2d(R2, R3):
                    met2_ok = False
    checks.append(("persistence_2d_rectangle_interleaving_metric_216triples", met2_ok))

    summary = "Interleaving1D_343=metric,Switch=(1/2,1),Rect2D_216=metric"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
