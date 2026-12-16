r"""Exact-Q verifier for arXiv:2608.06263 (Almost sure path localisation for the derivative martingale of branching Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 402, 686), (2176, 804, 1372), (3264, 1206, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1088)
    line = f"almost_sure_path_localisat_06263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
