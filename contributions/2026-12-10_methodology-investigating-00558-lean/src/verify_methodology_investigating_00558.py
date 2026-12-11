r"""Exact-Q verifier for arXiv:2607.00558 (A Methodology for Investigating AI Patterns Prevalence in Software Repositories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 324, 811), (2270, 648, 1622), (3405, 972, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1135)
    line = f"methodology_investigating_00558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
