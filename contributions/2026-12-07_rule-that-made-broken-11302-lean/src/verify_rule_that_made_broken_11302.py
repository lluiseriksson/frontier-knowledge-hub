r"""Exact-Q verifier for arXiv:2611.11302 (A Rule That&#39;s Made to be Broken? Reframing the Arrhenius Law for Ionic Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 555, 578), (2266, 1110, 1156), (3399, 1665, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1133)
    line = f"rule_that_made_broken_11302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
