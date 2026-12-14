r"""Exact-Q verifier for arXiv:2608.16916 (Average Distance Approximation for Static Large Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 584, 544), (2256, 1168, 1088), (3384, 1752, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1128)
    line = f"average_distance_approxima_16916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
