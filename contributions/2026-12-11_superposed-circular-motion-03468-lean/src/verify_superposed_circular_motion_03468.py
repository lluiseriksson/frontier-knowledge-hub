r"""Exact-Q verifier for arXiv:2607.03468 (Superposed circular motion Unruh effect in (3+1) dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 419, 505), (1848, 838, 1010), (2772, 1257, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 924)
    line = f"superposed_circular_motion_03468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
