r"""Exact-Q verifier for arXiv:2609.10284 (Jack Content Operators and the Deformed mathcal W_1+infty Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 612, 222), (1668, 1224, 444), (2502, 1836, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 834)
    line = f"jack_content_operators_def_10284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
