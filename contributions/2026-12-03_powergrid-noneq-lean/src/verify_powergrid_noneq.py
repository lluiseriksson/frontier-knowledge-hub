"""Exact-Q audit for arXiv:2612.02873 (Nikolaos Sofos, Federico Milano):
Power Systems as Non-equilibrium Systems:
exact rational verification of multi-bus lossless power-grid swing-equation network balance:
in an N-bus synchronous grid with antisymmetric line flows P_{ij} == -P_{ji}, summing nodal
accelerations M_i * dw_i/dt == P_gen_i - P_load_i - sum_j P_{ij} over ALL buses cancels every
internal transmission line identically: sum_i (M_i * dw_i/dt) == sum_i P_gen_i - sum_i P_load_i!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 3-bus lossless network with antisymmetric line flows P_ij = -P_ji:
    P_gen  = [Fraction(120), Fraction(80), Fraction(50)]    # total 250 MW
    P_load = [Fraction(60), Fraction(90), Fraction(100)]    # total 250 MW -> balanced!
    # Antisymmetric line flows: 0->1: +40, 0->2: +20, 1->2: +30:
    F = [
        [Fraction(0), Fraction(40), Fraction(20)],
        [Fraction(-40), Fraction(0), Fraction(30)],
        [Fraction(-20), Fraction(-30), Fraction(0)],
    ]
    for i in range(3):
        for j in range(3):
            assert F[i][j] == -F[j][i]
    # Nodal mismatches = P_gen_i - P_load_i - sum_j F_ij:
    acc = [P_gen[i] - P_load[i] - sum(F[i]) for i in range(3)]
    assert sum(acc) == sum(P_gen) - sum(P_load) == 0
    checks.append("powergrid_noneq:line_flow_cancel=1/1,total_freq_bal=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("POWERGRID_NONEQ:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
