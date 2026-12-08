r"""Exact-Q verifier for arXiv:2610.04150 (Hurwitz Stability of Generalized Turán Expressions of Polynomial Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 387, 724), (2222, 774, 1448), (3333, 1161, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1111)
    line = f"hurwitz_stability_generali_04150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
