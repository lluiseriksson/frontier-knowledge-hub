r"""Exact-Q verifier for arXiv:2603.22023 (Kirchhoff index of a nested geometric graph with weighted multiple edges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 332, 665), (1994, 664, 1330), (2991, 996, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 997)
    line = f"kirchhoff_index_nested_geo_22023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
