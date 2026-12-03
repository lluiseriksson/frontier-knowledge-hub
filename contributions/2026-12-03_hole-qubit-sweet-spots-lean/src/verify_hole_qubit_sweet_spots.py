"""Exact-Q verifier for hole spin qubit Zeeman splitting & common charge-noise sweet-spot cancellation (arXiv:2612.04055)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Principal-axis hole-qubit Zeeman splitting squared: E_Z^2(V) = (g_x(V) B_x)^2 + (g_z(V) B_z)^2
    # First-order charge-noise sensitivity: d(E_Z^2)/dV = 2 * (g_x * g'_x * B_x^2 + g_z * g'_z * B_z^2)
    # Sweet spot (zero 1st-order dephasing) occurs when B_z^2 / B_x^2 = -(g_x * g'_x) / (g_z * g'_z) > 0!
    # Two aligned qubits Q1, Q2 share a COMMON sweet spot iff their sensitivity ratios match!
    q1 = (Fraction(1), Fraction(4), Fraction(2), Fraction(-2))       # gx=1, dgx=4, gz=2, dgz=-2 -> ratio = -4/(-4) = 1
    q2 = (Fraction(3, 2), Fraction(2), Fraction(3), Fraction(-1))    # gx=3/2, dgx=2, gz=3, dgz=-1 -> ratio = -3/(-3) = 1!
    bx, bz = Fraction(1), Fraction(1)  # 45-degree magnetic field orientation!

    sens_ok = True
    for name, (gx, dgx, gz, dgz) in [("Q1", q1), ("Q2", q2)]:
        ez2 = (gx * bx) ** 2 + (gz * bz) ** 2
        dez2 = 2 * (gx * dgx * bx * bx + gz * dgz * bz * bz)
        if not (ez2 > 0 and dez2 == 0):
            sens_ok = False
        lines.append(f"{name}: E_Z^2={ez2} d(E_Z^2)/dV={dez2} sweet_spot={dez2==0}")
    ok &= sens_ok

    # 2. Off-sweet-spot field angle (Bx=2, Bz=1) produces non-zero linear charge-noise sensitivity
    gx1, dgx1, gz1, dgz1 = q1
    dez2_off = 2 * (gx1 * dgx1 * Fraction(2) ** 2 + gz1 * dgz1 * Fraction(1) ** 2)
    off_ok = (dez2_off == Fraction(24) and dez2_off != 0)
    ok &= off_ok
    lines.append(f"off_sweet_spot_sensitivity_Q1={dez2_off} nonzero={off_ok}")

    # 3. Exact common sweet-spot ratio invariance under scaling of g-tensor sensitivity by k > 0
    k = Fraction(3, 5)
    dez2_scaled = 2 * ((k * gx1) * dgx1 * bx * bx + (k * gz1) * dgz1 * bz * bz)
    sc_ok = (dez2_scaled == 0)
    ok &= sc_ok
    lines.append(f"common_sweet_spot_scale_invariance={sc_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
