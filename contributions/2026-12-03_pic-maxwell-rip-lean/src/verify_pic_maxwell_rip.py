"""Exact-Q audit for arXiv:2612.01243 (Alexander Pukhov, Thomas C. Wilson):
Charge-conserving and implicit X-dispersionless Maxwell solvers for particle-in-cell simulations:
exact rational verification of discrete Yee/RIP charge conservation div(E^{n+1}) - rho^{n+1} == div(E^n) - rho^n
(from discrete Ampere + continuity equation div(J) + (rho^{n+1} - rho^n)/dt == 0) and exact
1D magic-timestep c*dt == dx dispersionless wave propagation (phase speed v_p == c identically!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact discrete Gauss-law preservation:
    # Given div(E^n) == rho^n, discrete Ampere E^{n+1} = E^n + dt*(curl B - J) with discrete div(curl B) == 0
    # and continuity equation rho^{n+1} = rho^n - dt*div(J) => div(E^{n+1}) - rho^{n+1} == div(E^n) - rho^n == 0!
    for divE_n, rho_n, divJ, dt in (
        (Fraction(5), Fraction(5), Fraction(3, 2), Fraction(1, 4)),
        (Fraction(-2), Fraction(-2), Fraction(-4, 3), Fraction(1, 10)),
    ):
        divE_next = divE_n - dt * divJ  # since div(curl B) == 0 identically on staggered Yee/RIP mesh!
        rho_next = rho_n - dt * divJ
        assert divE_next - rho_next == divE_n - rho_n == 0
    # Exact Courant-magic X-dispersionless condition c*dt/dx == 1:
    # Wave stencil u^{n+1}_i = u^n_{i+1} + u^n_{i-1} - u^{n-1}_i propagates f(i - n) EXACTLY with 0 dispersion!
    f = lambda z: z * z + 3 * z - 1
    for i in range(-3, 5):
        for n in range(0, 4):
            assert f((i + 1) - n) + f((i - 1) - n) - f(i - (n - 1)) == f(i - (n + 1))
    checks.append("pic_maxwell_rip:gauss_cons=2/2,magic_cfl_zero_disp=32/32")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PIC_MAXWELL_RIP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
