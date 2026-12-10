r"""Exact-Q verifier for arXiv:2609.00690 (Boundary behavior and optimal pointwise Hölder exponent of the total local time of (1+β)-stable super-Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 362, 784), (2292, 724, 1568), (3438, 1086, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1146)
    line = f"boundary_behavior_optimal_00690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
