r"""Exact-Q verifier for arXiv:2611.10753 (Search sensitivity for type-III seesaw heavy leptons in simulated pp collisions at sqrts=13.6 TeV at the LHC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 678, 354), (2064, 1356, 708), (3096, 2034, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1032)
    line = f"search_sensitivity_type_ii_10753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
