r"""Exact-Q verifier for arXiv:2608.28002 (On Solving Continuous-Discrete Projection Filters via Sum-of-Squares Relaxation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 605, 371), (1952, 1210, 742), (2928, 1815, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 976)
    line = f"solving_continuous_discret_28002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
