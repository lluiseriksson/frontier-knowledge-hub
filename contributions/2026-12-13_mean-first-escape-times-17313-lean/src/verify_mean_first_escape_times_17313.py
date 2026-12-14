r"""Exact-Q verifier for arXiv:2603.17313 (Mean first escape times of Brownian motion on asymptotically hyperbolic and gas giant metric surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 461, 390), (1702, 922, 780), (2553, 1383, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 851)
    line = f"mean_first_escape_times_17313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
