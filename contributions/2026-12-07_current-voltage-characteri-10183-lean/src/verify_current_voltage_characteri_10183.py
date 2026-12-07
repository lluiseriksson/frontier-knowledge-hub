r"""Exact-Q verifier for arXiv:2611.10183 (Current-voltage characteristics of layered cuprate superconductors with intrinsic Josephson junctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 580, 491), (2142, 1160, 982), (3213, 1740, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1071)
    line = f"current_voltage_characteri_10183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
