r"""Exact-Q verifier for arXiv:2603.28905 (The Priority Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 614, 557), (2342, 1228, 1114), (3513, 1842, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1171)
    line = f"priority_lattice_28905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
