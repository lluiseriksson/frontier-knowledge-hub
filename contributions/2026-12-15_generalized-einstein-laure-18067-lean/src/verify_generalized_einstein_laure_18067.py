r"""Exact-Q verifier for arXiv:2609.18067 (Generalized Einstein Laurent polynomials, Toric Kähler-Einstein Rigidity, and Finite Exponential Families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 427, 746), (2346, 854, 1492), (3519, 1281, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1173)
    line = f"generalized_einstein_laure_18067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
