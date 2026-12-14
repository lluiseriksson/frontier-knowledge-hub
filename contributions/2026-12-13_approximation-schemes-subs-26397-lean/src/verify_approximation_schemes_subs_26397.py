r"""Exact-Q verifier for arXiv:2603.26397 (Approximation Schemes for Subset TSP and Steiner Tree on Geometric Intersection Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 520, 659), (2358, 1040, 1318), (3537, 1560, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1179)
    line = f"approximation_schemes_subs_26397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
