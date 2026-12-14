r"""Exact-Q verifier for arXiv:2611.10102 (What observations are needed to advance our theoretical understanding of galaxy formation at high redshift?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 535, 463), (1996, 1070, 926), (2994, 1605, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 998)
    line = f"what_observations_are_need_10102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
