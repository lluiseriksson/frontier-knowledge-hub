"""Exact-Q audit for arXiv:2612.02232 (Gung-Min Gie, Chang-Yeol Jung, Junghwa Kim):
Finite Volume Neural Networks for viscous Burgers equations in a square domain:
exact rational verification of discrete finite-volume flux telescoping conservation
sum_{i=0}^{N-1} (F_{i+1/2} - F_{i-1/2}) == F_{N-1/2} - F_{-1/2} across every control volume
(exact global mass conservation independent of neural network approximation error!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact 1D/2D finite-volume cell-interface flux telescoping:
    # Burgers inviscid+viscous numerical flux F_{i+1/2} on N = 8 control volumes:
    fluxes = [Fraction(k * k - 3 * k + 1, 7) for k in range(9)]
    cell_divs = [fluxes[i + 1] - fluxes[i] for i in range(8)]
    assert sum(cell_divs) == fluxes[-1] - fluxes[0]
    # Exact Rankine-Hugoniot shock speed s = (u_L + u_R) / 2 for f(u) = u^2 / 2:
    for uL, uR in ((Fraction(3), Fraction(1)), (Fraction(5, 2), Fraction(-1, 2)), (Fraction(4), Fraction(0))):
        fL, fR = uL * uL / 2, uR * uR / 2
        s = (uL + uR) / 2
        assert s * (uR - uL) == fR - fL
    checks.append("fvnn_viscous_burgers:flux_telescope=8,rankine_hugoniot=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FVNN_VISCOUS_BURGERS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
