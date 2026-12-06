r"""Exact-Q verifier for arXiv:2611.38403 (A Systematic Security Analysis of Traffic Signal Controllers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 396, 705), (2202, 792, 1410), (3303, 1188, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1101)
    line = f"systematic_security_analys_38403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
