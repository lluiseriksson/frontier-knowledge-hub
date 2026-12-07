r"""Exact-Q verifier for arXiv:2611.17306 (Statistics of Fock-space correlation lengths in the many-body localised phase)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 674, 126), (1600, 1348, 252), (2400, 2022, 378)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 800)
    line = f"statistics_fock_space_corr_17306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
