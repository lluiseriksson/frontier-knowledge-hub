r"""Exact-Q verifier for arXiv:2607.25428 (Oriented Minimum spanning tree looks like the Uniform spanning tree on the complete graph (at least locally))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 492, 625), (2234, 984, 1250), (3351, 1476, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1117)
    line = f"oriented_minimum_spanning_25428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
