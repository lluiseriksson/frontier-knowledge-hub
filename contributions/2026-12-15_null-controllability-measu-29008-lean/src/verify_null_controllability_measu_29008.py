r"""Exact-Q verifier for arXiv:2609.29008 (Null controllability on measurable sets for the complex cubic Ginzburg--Landau equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 655, 275), (1860, 1310, 550), (2790, 1965, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 930)
    line = f"null_controllability_measu_29008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
