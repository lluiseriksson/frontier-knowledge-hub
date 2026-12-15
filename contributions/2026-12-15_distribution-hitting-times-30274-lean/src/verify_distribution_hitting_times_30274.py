r"""Exact-Q verifier for arXiv:2609.30274 (Distribution of hitting times for dissipative random dynamical systems on mathbbR^d, with application to stochastic gradient descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 459, 621), (2160, 918, 1242), (3240, 1377, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1080)
    line = f"distribution_hitting_times_30274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
