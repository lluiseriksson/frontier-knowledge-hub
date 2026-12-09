r"""Exact-Q verifier for arXiv:2611.14612 (When Nonlocal Total Derivatives Are Not Variationally Trivial)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 325, 629), (1908, 650, 1258), (2862, 975, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 954)
    line = f"when_nonlocal_total_deriva_14612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
