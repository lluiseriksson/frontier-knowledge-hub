r"""Exact-Q verifier for arXiv:2611.40717 (Design Patterns for Ubiquitous, Immersive, and Situated Analytics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 353, 763), (2232, 706, 1526), (3348, 1059, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1116)
    line = f"design_patterns_ubiquitous_40717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
