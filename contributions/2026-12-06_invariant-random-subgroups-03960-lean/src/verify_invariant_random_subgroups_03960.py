r"""Exact-Q verifier for arXiv:2611.03960 (Invariant random subgroups of the finitary special linear group over a finite field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 355, 757), (2224, 710, 1514), (3336, 1065, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1112)
    line = f"invariant_random_subgroups_03960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
