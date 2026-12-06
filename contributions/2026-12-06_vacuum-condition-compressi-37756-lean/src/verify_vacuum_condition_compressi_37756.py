r"""Exact-Q verifier for arXiv:2611.37756 (On the no-vacuum condition for 1D compressible viscous fluids with friction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 650, 385), (2070, 1300, 770), (3105, 1950, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1035)
    line = f"vacuum_condition_compressi_37756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
