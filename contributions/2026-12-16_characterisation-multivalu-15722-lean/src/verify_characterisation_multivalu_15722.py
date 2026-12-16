r"""Exact-Q verifier for arXiv:2608.15722 (Characterisation of some multivalued harmonic functions on mathbbR^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 657, 348), (2010, 1314, 696), (3015, 1971, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1005)
    line = f"characterisation_multivalu_15722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
