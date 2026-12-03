"""Exact-Q verifier for discrete Helmholtz Wiener-Hopf kernel factorization & 5-point harmonicity (arXiv:2612.04082)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact 1D discrete Helmholtz Wiener-Hopf Laurent factorization:
    # K(z) = z + z^{-1} - (r + r^{-1}) = -(1/r) * (1 - r*z) * (1 - r*z^{-1})
    wh_ok = True
    for r in [Fraction(1, 2), Fraction(1, 3), Fraction(2, 3), Fraction(3, 5)]:
        c_helm = r + Fraction(1) / r
        for z in [Fraction(1), Fraction(2), Fraction(3, 2), Fraction(-1, 2), Fraction(5, 3)]:
            lhs = z + Fraction(1) / z - c_helm
            rhs = -(Fraction(1) / r) * (1 - r * z) * (1 - r / z)
            if lhs != rhs:
                wh_ok = False
    ok &= wh_ok
    lines.append(f"discrete_wiener_hopf_factorization_grid={wh_ok}")

    # 2. 5-point square-lattice discrete Laplacian Delta_h u(x,y) = (u(x+h,y)+u(x-h,y)+u(x,y+h)+u(x,y-h)-4u(x,y))/h^2
    # Exact annihilation on harmonic polynomials: a*x + b*y + c, x^2 - y^2, x*y, x^3 - 3*x*y^2
    harm_polys = [
        lambda x, y: 3 * x - 5 * y + 7,
        lambda x, y: x * x - y * y,
        lambda x, y: x * y,
        lambda x, y: x ** 3 - 3 * x * y * y,
    ]
    h = Fraction(1, 3)
    harm_ok = True
    for f in harm_polys:
        for x, y in [(Fraction(0), Fraction(0)), (Fraction(1, 2), Fraction(-2, 3)), (Fraction(2), Fraction(5, 4))]:
            lap = (f(x + h, y) + f(x - h, y) + f(x, y + h) + f(x, y - h) - 4 * f(x, y)) / (h * h)
            if lap != 0:
                harm_ok = False
    ok &= harm_ok
    lines.append(f"5pt_lattice_harmonic_polynomials_exact_zero={harm_ok}")

    # 3. Exact isotropy / continuum limit error on u(x,y) = x^4 + y^4:
    # Continuous Delta u = 12*(x^2 + y^2); discrete Delta_h u = 12*(x^2 + y^2) + 4*h^2 -> exact O(h^2) inner error = 4*h^2!
    x0, y0 = Fraction(3, 2), Fraction(-1, 4)
    u4 = lambda x, y: x ** 4 + y ** 4
    err_ok = True
    for h_val in [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)]:
        lap_h = (u4(x0 + h_val, y0) + u4(x0 - h_val, y0) + u4(x0, y0 + h_val) + u4(x0, y0 - h_val) - 4 * u4(x0, y0)) / (h_val * h_val)
        lap_cont = 12 * (x0 * x0 + y0 * y0)
        if lap_h - lap_cont != 4 * h_val * h_val:
            err_ok = False
    ok &= err_ok
    lines.append(f"continuum_limit_O_h2_error_exact_4h2={err_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
