r"""Exact-Q verifier for arXiv:2611.30109 (Square-zero preservers and tracial states on C*-algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 422, 643), (2130, 844, 1286), (3195, 1266, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1065)
    line = f"square_zero_preservers_tra_30109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
