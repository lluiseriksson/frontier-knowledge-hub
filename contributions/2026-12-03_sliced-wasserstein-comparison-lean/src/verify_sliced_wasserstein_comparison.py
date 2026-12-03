"""Exact-Q verifier for Sliced vs Max-Sliced vs Full Wasserstein distance chain SW_2 <= MaxSW_2 <= W_2 (arXiv:2612.02888)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact 2D Dirac separation d = (dx, dy):
    # Full W_2^2 = dx^2 + dy^2; average over orthogonal unit directions {(1,0),(0,1)} gives SW_2^2 = (dx^2 + dy^2)/2
    # Average over 4 unit directions {(1,0),(0,1),(3/5,4/5),(-4/5,3/5)} ALSO equals (dx^2 + dy^2)/2 identically!
    dirs = [
        (Fraction(1), Fraction(0)),
        (Fraction(0), Fraction(1)),
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(-4, 5), Fraction(3, 5)),
    ]
    vec_ok = True
    for dx, dy in [(Fraction(3), Fraction(4)), (Fraction(1, 2), Fraction(-5, 3)), (Fraction(7), Fraction(0))]:
        w2_sq = dx * dx + dy * dy
        projs = [(tx * dx + ty * dy) ** 2 for tx, ty in dirs]
        sw2_sq = sum(projs) / len(projs)
        max_sw_sq = max(projs)
        if not (sw2_sq == w2_sq / 2 and sw2_sq <= max_sw_sq <= w2_sq):
            vec_ok = False
    ok &= vec_ok
    lines.append(f"sliced_vs_maxsliced_vs_full_W2_2d_exact={vec_ok}")

    # 2. Exact projection contraction |<theta, x - y>|^2 <= ||theta||^2 * ||x - y||^2 across rational directions
    contr_ok = True
    for tx, ty in [(Fraction(3, 5), Fraction(4, 5)), (Fraction(5, 13), Fraction(-12, 13)), (Fraction(8, 17), Fraction(15, 17))]:
        for dx, dy in [(Fraction(2), Fraction(-3)), (Fraction(5), Fraction(1)), (Fraction(-4), Fraction(7))]:
            lhs = (tx * dx + ty * dy) ** 2
            rhs = (tx * tx + ty * ty) * (dx * dx + dy * dy)
            if rhs - lhs != (tx * dy - ty * dx) ** 2 or lhs > rhs:
                contr_ok = False
    ok &= contr_ok
    lines.append(f"projection_contraction_lagrange_grid={contr_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
