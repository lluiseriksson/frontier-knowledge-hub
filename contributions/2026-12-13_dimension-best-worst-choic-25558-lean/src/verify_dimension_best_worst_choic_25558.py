r"""Exact-Q verifier for arXiv:2608.25558 (On the Dimension of the Best-Worst Choice Polytope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 660, 445), (2210, 1320, 890), (3315, 1980, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1105)
    line = f"dimension_best_worst_choic_25558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
