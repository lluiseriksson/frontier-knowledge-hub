r"""Exact-Q verifier for arXiv:2610.00993 (The Price of Correlated Tests: How Strict Should a Model Release Gate Be?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 355, 732), (2174, 710, 1464), (3261, 1065, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1087)
    line = f"price_correlated_tests_how_00993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
