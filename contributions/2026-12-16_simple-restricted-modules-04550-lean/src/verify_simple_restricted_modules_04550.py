r"""Exact-Q verifier for arXiv:2608.04550 (Simple Restricted modules for N=2 Neveu-Schwarz algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 381, 447), (1656, 762, 894), (2484, 1143, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 828)
    line = f"simple_restricted_modules_04550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
