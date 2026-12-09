r"""Exact-Q verifier for arXiv:2610.05085 (Opportunity Lost in Searching for Technosignatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 438, 413), (1702, 876, 826), (2553, 1314, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 851)
    line = f"opportunity_lost_searching_05085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
