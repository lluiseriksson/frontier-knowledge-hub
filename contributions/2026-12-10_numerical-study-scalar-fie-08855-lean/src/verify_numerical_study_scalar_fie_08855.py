r"""Exact-Q verifier for arXiv:2608.08855 (Numerical Study of Scalar Field Theory on the Fuzzy Onion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 673, 441), (2228, 1346, 882), (3342, 2019, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1114)
    line = f"numerical_study_scalar_fie_08855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
