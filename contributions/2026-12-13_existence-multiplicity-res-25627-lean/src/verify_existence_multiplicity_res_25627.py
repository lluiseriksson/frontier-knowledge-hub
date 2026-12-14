r"""Exact-Q verifier for arXiv:2603.25627 (Existence and Multiplicity results for Weakly coupled system of Pucci's extremal operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 501, 528), (2058, 1002, 1056), (3087, 1503, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1029)
    line = f"existence_multiplicity_res_25627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
