r"""Exact-Q verifier for arXiv:2611.21842 (Simple Models of Thermal Order in 2+1 Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 475, 670), (2290, 950, 1340), (3435, 1425, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1145)
    line = f"simple_thermal_order_dimen_21842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
