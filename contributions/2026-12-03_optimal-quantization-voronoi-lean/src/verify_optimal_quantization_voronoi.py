"""Exact-Q verifier for Lloyd-Max L^2 optimal quantization centroid & Voronoi midpoint partition (arXiv:2612.04063)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact Steiner / Lloyd-Max L^2 quantization distortion identity on N points:
    # sum_{i=1}^N (x_i - c)^2 == sum_{i=1}^N (x_i - x_bar)^2 + N * (x_bar - c)^2
    xs = [Fraction(-3), Fraction(-1), Fraction(1), Fraction(3)]
    xbar = sum(xs) / len(xs)
    min_d = sum((x - xbar) ** 2 for x in xs)
    st_ok = True
    for c in [Fraction(-2), Fraction(-1, 2), Fraction(0), Fraction(3, 4), Fraction(2)]:
        d_c = sum((x - c) ** 2 for x in xs)
        if d_c != min_d + len(xs) * ((xbar - c) ** 2) or d_c < min_d:
            st_ok = False
    ok &= st_ok
    lines.append(f"lloyd_max_1pt_distortion: xbar={xbar} min_D1={min_d} steiner_exact={st_ok}")

    # 2. Optimal 2-point Voronoi quantization of {-3, -1, 1, 3}:
    # Voronoi split at midpoint 0 -> cells {-3, -1} (centroid -2) and {1, 3} (centroid +2)
    # Total distortion D_2 = 1 + 1 + 1 + 1 = 4 vs D_1 = 20 (exact 5x reduction!)
    d2 = sum(min((x - Fraction(-2)) ** 2, (x - Fraction(2)) ** 2) for x in xs)
    q2_ok = (d2 == Fraction(4) and min_d == Fraction(20) and min_d == 5 * d2)
    ok &= q2_ok
    lines.append(f"optimal_2pt_quantization: D1={min_d} D2={d2} gain_5x={q2_ok}")

    # 3. Exact Voronoi boundary equivalence for c1 < c2: (x - c1)^2 <= (x - c2)^2 <=> 2*x <= c1 + c2
    c1, c2 = Fraction(-2), Fraction(3)
    vor_ok = all((((x - c1) ** 2 <= (x - c2) ** 2) == (2 * x <= c1 + c2))
                 for x in [Fraction(-3), Fraction(0), Fraction(1, 2), Fraction(1), Fraction(4)])
    ok &= vor_ok
    lines.append(f"voronoi_midpoint_boundary_exact={vor_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
