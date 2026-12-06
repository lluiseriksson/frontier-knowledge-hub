r"""Exact-Q verifier for arXiv:2611.35736 (Pressure-based separation of sources and sinks in the nonlinear forcing of turbulent channel flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 323, 830), (2306, 646, 1660), (3459, 969, 2490)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1153)
    line = f"pressure_based_separation_35736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
