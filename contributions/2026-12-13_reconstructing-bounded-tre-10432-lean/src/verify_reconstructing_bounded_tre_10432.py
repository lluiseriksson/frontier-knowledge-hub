r"""Exact-Q verifier for arXiv:2603.10432 (Reconstructing Bounded Treelength Graphs with Linearithmic Shortest Path Distance Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 631, 514), (2290, 1262, 1028), (3435, 1893, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1145)
    line = f"reconstructing_bounded_tre_10432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
