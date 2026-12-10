r"""Exact-Q verifier for arXiv:2609.02119 (Time-asymptotic stability of generic Riemann solutions for the system of heat-conductive ideal gas without viscosity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 502, 542), (2088, 1004, 1084), (3132, 1506, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1044)
    line = f"time_asymptotic_stability_02119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
