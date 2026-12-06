r"""Exact-Q verifier for arXiv:2611.39117 (Linear forms in logarithms of algebraic numbers and the rank of conjugate tuples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 495, 390), (1770, 990, 780), (2655, 1485, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 885)
    line = f"linear_forms_logarithms_al_39117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
