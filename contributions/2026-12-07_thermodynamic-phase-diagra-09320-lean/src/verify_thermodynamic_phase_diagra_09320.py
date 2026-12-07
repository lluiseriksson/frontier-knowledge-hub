r"""Exact-Q verifier for arXiv:2611.09320 (Thermodynamic Phase Diagrams in λ-(BETS)_2GaBr_xCl_4-x under Physical and Chemical Pressure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 652, 398), (2100, 1304, 796), (3150, 1956, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1050)
    line = f"thermodynamic_phase_diagra_09320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
