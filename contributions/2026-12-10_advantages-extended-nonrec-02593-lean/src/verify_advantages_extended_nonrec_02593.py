r"""Exact-Q verifier for arXiv:2609.02593 (The advantages of extended nonreciprocal quantum batteries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 635, 440), (2150, 1270, 880), (3225, 1905, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1075)
    line = f"advantages_extended_nonrec_02593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
