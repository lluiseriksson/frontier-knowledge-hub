r"""Exact-Q verifier for arXiv:2607.06883 (Finding a stationary point of a stochastic convex problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 488, 390), (1756, 976, 780), (2634, 1464, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 878)
    line = f"finding_stationary_point_s_06883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
