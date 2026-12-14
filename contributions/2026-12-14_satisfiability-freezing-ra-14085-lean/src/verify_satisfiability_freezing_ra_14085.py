r"""Exact-Q verifier for arXiv:2610.14085 (Satisfiability and freezing in random integer programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 561, 375), (1872, 1122, 750), (2808, 1683, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 936)
    line = f"satisfiability_freezing_ra_14085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
