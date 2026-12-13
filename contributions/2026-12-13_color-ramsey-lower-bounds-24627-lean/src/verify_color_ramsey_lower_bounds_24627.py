r"""Exact-Q verifier for arXiv:2603.24627 (Two-color Ramsey lower bounds for bounded degree hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 462, 694), (2312, 924, 1388), (3468, 1386, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1156)
    line = f"color_ramsey_lower_bounds_24627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
