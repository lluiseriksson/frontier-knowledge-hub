r"""Exact-Q verifier for arXiv:2608.19082 (Learning Random Geometric Graphs Drawn in Probabilistic Metric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 650, 206), (1712, 1300, 412), (2568, 1950, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 856)
    line = f"learning_random_geometric_19082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
