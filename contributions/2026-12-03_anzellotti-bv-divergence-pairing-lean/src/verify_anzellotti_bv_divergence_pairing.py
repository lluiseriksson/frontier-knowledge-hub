"""Exact-Q verifier for discrete Anzellotti BV-divergence Gauss-Green pairing & total variation additivity (arXiv:2612.04079)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact discrete Anzellotti Gauss-Green pairing on N-node 1D grid:
    # sum_{i=0}^{N-2} u_i*(F_{i+1} - F_i) + sum_{i=0}^{N-2} (u_{i+1} - u_i)*F_{i+1} == u_{N-1}*F_{N-1} - u_0*F_0
    cases = [
        ("heaviside_jump", [Fraction(0), Fraction(0), Fraction(1), Fraction(1)],
                           [Fraction(1), Fraction(3), Fraction(5), Fraction(7)]),
        ("smooth_rational", [Fraction(1, 2), Fraction(3, 4), Fraction(-1, 3), Fraction(5, 2), Fraction(2)],
                            [Fraction(-1), Fraction(2, 3), Fraction(4, 5), Fraction(-3, 2), Fraction(7, 4)]),
    ]
    gg_ok = True
    for name, u, F in cases:
        n = len(u)
        div_term = sum(u[i] * (F[i + 1] - F[i]) for i in range(n - 1))
        grad_term = sum((u[i + 1] - u[i]) * F[i + 1] for i in range(n - 1))
        bdy_flux = u[-1] * F[-1] - u[0] * F[0]
        if div_term + grad_term != bdy_flux:
            gg_ok = False
        lines.append(f"{name}: u*divF={div_term} Du*F={grad_term} sum={div_term+grad_term} bdy={bdy_flux}")
    ok &= gg_ok

    # 2. Total variation triangle inequality & exact monotone additivity
    u_mono = [Fraction(0), Fraction(1, 3), Fraction(3, 4), Fraction(2)]
    tv_mono = sum(abs(u_mono[i + 1] - u_mono[i]) for i in range(3))
    u_osc = [Fraction(0), Fraction(2), Fraction(1), Fraction(2)]
    tv_osc = sum(abs(u_osc[i + 1] - u_osc[i]) for i in range(3))
    tv_ok = (tv_mono == u_mono[-1] - u_mono[0] and tv_osc == Fraction(4) > abs(u_osc[-1] - u_osc[0]))
    ok &= tv_ok
    lines.append(f"bv_total_variation: mono_exact={tv_mono} osc={tv_osc} ok={tv_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
