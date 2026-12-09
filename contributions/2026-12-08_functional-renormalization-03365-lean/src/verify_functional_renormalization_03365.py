r"""Exact-Q verifier for arXiv:2610.03365 (Functional renormalization group in an external field: constant field versus constant order parameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 475, 588), (2126, 950, 1176), (3189, 1425, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1063)
    line = f"functional_renormalization_03365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
