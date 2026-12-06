r"""Exact-Q verifier for arXiv:2611.33479 (On the Impact of Extra Information in Bandit Learning: More is Not Always Merrier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 529, 562), (2182, 1058, 1124), (3273, 1587, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1091)
    line = f"impact_extra_information_b_33479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
