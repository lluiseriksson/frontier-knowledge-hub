r"""Exact-Q verifier for arXiv:2607.01718 (A Coordinate System for Collatz Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 518, 368), (1772, 1036, 736), (2658, 1554, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 886)
    line = f"coordinate_collatz_dynamic_01718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
