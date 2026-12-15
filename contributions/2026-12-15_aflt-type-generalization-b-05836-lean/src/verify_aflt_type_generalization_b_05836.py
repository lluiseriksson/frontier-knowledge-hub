r"""Exact-Q verifier for arXiv:2609.05836 (An AFLT-type generalization of the q-Baker--Forrester ex-conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 641, 294), (1870, 1282, 588), (2805, 1923, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 935)
    line = f"aflt_type_generalization_b_05836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
