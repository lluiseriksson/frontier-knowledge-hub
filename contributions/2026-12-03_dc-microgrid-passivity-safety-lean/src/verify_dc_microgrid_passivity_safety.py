"""Exact-Q verifier for RLC DC microgrid passivity dissipation & decentralized line power balance (arXiv:2612.04182)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Single DGU RLC passivity: dV/dt = i*(-R*i - v + u) + v*(i - G*v) = u*i - R*i^2 - G*v^2 <= u*i
    R, G = Fraction(3, 5), Fraction(1, 4)
    pass_ok = True
    for i, v, u in [
        (Fraction(2), Fraction(12), Fraction(15)),
        (Fraction(-1, 2), Fraction(5, 3), Fraction(0)),
        (Fraction(7, 4), Fraction(-3, 2), Fraction(4)),
    ]:
        dvdt = i * (-R * i - v + u) + v * (i - G * v)
        expected = u * i - R * i * i - G * v * v
        if dvdt != expected or dvdt > u * i:
            pass_ok = False
    ok &= pass_ok
    lines.append(f"single_dgu_rlc_passivity={pass_ok}")

    # 2. Two-DGU interconnected DC microgrid with resistive transmission line R12 > 0
    # Coupling currents: i12 = (v1 - v2)/R12 enters DGU2 and leaves DGU1 -> net coupling power = -(v1 - v2)^2 / R12 <= 0
    R12 = Fraction(2, 5)
    v1, v2 = Fraction(48), Fraction(47)
    i12 = (v1 - v2) / R12
    p_coup = -v1 * i12 + v2 * i12
    p_loss = -R12 * i12 * i12
    coup_ok = (p_coup == p_loss and p_coup == Fraction(-5, 2) and p_coup <= 0)
    ok &= coup_ok
    lines.append(f"two_dgu_line_dissipation: p_coup={p_coup} exact_neg_R12_i2={coup_ok}")

    # 3. Exact steady-state equilibrium for DGU: 0 = -R*i* - v* + u*, 0 = i* - G*v*
    # => i* = G*v*, u* = (1 + R*G)*v*, exact steady power u* * i* = R*(i*)^2 + G*(v*)^2 (dV/dt = 0)
    v_eq = Fraction(48)
    i_eq = G * v_eq
    u_eq = (1 + R * G) * v_eq
    dv_eq = i_eq * (-R * i_eq - v_eq + u_eq) + v_eq * (i_eq - G * v_eq)
    eq_ok = (i_eq == Fraction(12) and u_eq == Fraction(276, 5) and dv_eq == 0)
    ok &= eq_ok
    lines.append(f"dgu_equilibrium: v*={v_eq} i*={i_eq} u*={u_eq} dVdt_eq={dv_eq} ok={eq_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
