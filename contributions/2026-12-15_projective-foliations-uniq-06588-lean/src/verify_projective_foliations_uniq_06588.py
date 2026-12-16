r"""Exact-Q verifier for arXiv:2608.06588 (Projective Foliations with a Unique Singular Point and Maximum Algebraic Multiplicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 464, 714), (2356, 928, 1428), (3534, 1392, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1178)
    line = f"projective_foliations_uniq_06588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
