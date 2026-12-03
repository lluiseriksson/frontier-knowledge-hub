"""Exact-Q verifier for singular loss landscape L(x,y)=(xy)^2 Hessian degeneracy & flat-basin selection (arXiv:2612.04186)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Singular loss L(x, y) = (x * y)^2: global minimum set {x=0} U {y=0}
    # Hessian H(x,y) = [[2*y^2, 4*x*y], [4*x*y, 2*x^2]], det H = -12 * x^2 * y^2
    # On singular axis y=0: H = [[0, 0], [0, 2*x^2]] (rank 1 for x!=0, rank 0 at singular origin (0,0)!)
    pts_axis = [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(3, 2), Fraction(0)), (Fraction(0), Fraction(-2))]
    axis_ok = True
    for x, y in pts_axis:
        L = (x * y) ** 2
        h11, h12, h22 = 2 * y * y, 4 * x * y, 2 * x * x
        det_h = h11 * h22 - h12 * h12
        if L != 0 or det_h != 0:
            axis_ok = False
    ok &= axis_ok
    lines.append(f"singular_valley_xy_sq: zero_loss_and_detH_zero_on_axes={axis_ok}")

    # 2. Flat vs sharp minimizer basin volume ratio under quadratic approximation:
    # For 1D basin a*x^2 <= eps, half-width^2 = eps / a -> flatter basin (smaller a) has strictly larger sublevel set!
    a_flat, a_sharp = Fraction(1, 2), Fraction(4)
    eps = Fraction(1, 10)
    w2_flat = eps / a_flat
    w2_sharp = eps / a_sharp
    ratio = w2_flat / w2_sharp
    basin_ok = (w2_flat > w2_sharp and ratio == Fraction(8))
    ok &= basin_ok
    lines.append(f"flat_vs_sharp_sublevel: w2_flat={w2_flat} > w2_sharp={w2_sharp} ratio={ratio} ok={basin_ok}")

    # 3. Degeneracy rank drop at singular intersection (0,0): Tr H(0,0) = 0 vs Tr H(x,0) = 2*x^2 > 0
    tr_origin = 2 * Fraction(0) ** 2 + 2 * Fraction(0) ** 2
    tr_reg = 2 * Fraction(0) ** 2 + 2 * Fraction(3, 2) ** 2
    deg_ok = (tr_origin == 0 and tr_reg == Fraction(9, 2) > 0)
    ok &= deg_ok
    lines.append(f"singular_origin_rank_drop: tr(0,0)={tr_origin} tr(3/2,0)={tr_reg} ok={deg_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
