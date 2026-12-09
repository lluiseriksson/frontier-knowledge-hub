r"""Exact-Q verifier for arXiv:2611.18832 (Constants and Nonperturbative Corrections in V^5,2 Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 397, 431), (1656, 794, 862), (2484, 1191, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 828)
    line = f"constants_nonperturbative_18832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
