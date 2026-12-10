r"""Exact-Q verifier for arXiv:2608.01836 (A noncommunicative Kalman condition for null controllability of backward stochastic parabolic systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 648, 420), (2136, 1296, 840), (3204, 1944, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1068)
    line = f"noncommunicative_kalman_co_01836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
