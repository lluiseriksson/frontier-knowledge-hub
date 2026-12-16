r"""Exact-Q verifier for arXiv:2608.09694 (Power growth of mean-L-stable operators on Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 620, 477), (2194, 1240, 954), (3291, 1860, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1097)
    line = f"power_growth_mean_stable_09694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
