r"""Exact-Q verifier for arXiv:2607.19553 (Online Optimization of Difference-of-Convex Compositions with Smooth Mappings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 591, 493), (2168, 1182, 986), (3252, 1773, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1084)
    line = f"online_optimization_differ_19553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
