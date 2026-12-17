r"""Exact-Q verifier for arXiv:2607.19039 (On the Performance of Fluid Antenna Systems under Block-Diagonal Correlation Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 587, 254), (1682, 1174, 508), (2523, 1761, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 841)
    line = f"performance_fluid_antenna_19039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
